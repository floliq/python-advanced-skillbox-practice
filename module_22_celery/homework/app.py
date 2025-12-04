import os
import uuid
from datetime import datetime
from json import loads, dumps

from celery import group, chain
from flask import Flask, request, jsonify

from config import UPLOAD_FOLDER, ALLOWED_EXTENSIONS
from redis_client import client
from tasks import (
    blur_image_task,
    archive_files_task,
    send_email_task,
    cleanup_directory_task,
)

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/blur", methods=["POST"])
def blur():
    upload_folder = app.config["UPLOAD_FOLDER"]

    if not os.path.exists(upload_folder) or not os.path.isdir(upload_folder):
        os.makedirs(upload_folder, exist_ok=True)

    email = request.form.get("email")
    images = request.files.getlist("images")

    if not email:
        return jsonify({"error": "Email is required"}), 400

    if not images or all(img.filename == "" for img in images):
        return jsonify({"error": "No images selected"}), 400

    for file in images:
        if file.filename:
            file_extension = (
                file.filename.rsplit(".", 1)[1].lower() if "." in file.filename else ""
            )
            if file_extension not in ALLOWED_EXTENSIONS:
                return (
                    jsonify(
                        {
                            "error": f'File {file.filename} has invalid extension. Allowed: {", ".join(ALLOWED_EXTENSIONS)}'
                        }
                    ),
                    400,
                )

    email_main_dir = os.path.join(upload_folder, email)
    os.makedirs(email_main_dir, exist_ok=True)

    current_datetime = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    email_session_dir = os.path.join(email_main_dir, current_datetime)
    os.makedirs(email_session_dir, exist_ok=True)

    tasks = []
    for file in images:
        filename = file.filename
        file_path = os.path.join(email_session_dir, filename)
        file.save(file_path)

        blurred_filename = f"blur_{filename}"
        blurred_path = os.path.join(email_session_dir, blurred_filename)
        tasks.append(blur_image_task.s(file_path, blurred_path))

    image_processing_group = group(tasks)
    group_result = image_processing_group.apply_async()
    group_id = group_result.id

    archive_name = os.path.join(email_main_dir, current_datetime)
    archive_path = f"{archive_name}.zip"
    order_id = str(uuid.uuid4())

    workflow = chain(
        archive_files_task.si(email_session_dir, "zip"),
        send_email_task.si(order_id, email, archive_path),
        cleanup_directory_task.si(email_session_dir),
    )

    result = workflow.apply_async()

    return (
        jsonify(
            {
                "tasks": len(tasks),
                "group_id": group_id,
                "chain_id": result.id,
                "session_dir": email_session_dir,
                "archive_name": f"{archive_name}.zip",
                "email": email,
            }
        ),
        202,
    )


@app.route("/status/<group_id>", methods=["GET"])
def get_group_status(group_id):
    from tasks import app

    result = app.GroupResult.restore(group_id)

    if result:
        status = {
            "group_id": group_id,
            "completed": f"{result.completed_count()} of {len(result)}",
            "tasks_statuses": [
                {"name": task.id, "status": task.status.lower()}
                for task in result.children
            ],
        }

        return jsonify(status), 200
    else:
        return jsonify({"error": "Invalid group_id"}), 404


@app.route("/subscribe", methods=["POST"])
def subscribe():
    email = request.form.get("email")

    if not email:
        return jsonify({"error": "Email is required"}), 400

    subscribe_data = client.get("subscribes")

    if subscribe_data:
        subscribe_dict = loads(subscribe_data)
    else:
        subscribe_dict = {}

    subscribe_dict[email] = True
    client.set("subscribes", dumps(subscribe_dict))

    return (
        jsonify(
            {
                "message": "You have successfully subscribed to the newsletter!",
                "email": email,
                "subscribed": True,
            }
        ),
        200,
    )


@app.route("/unsubscribe", methods=["POST"])
def unsubscribe():
    email = request.form.get("email")

    if not email:
        return jsonify({"error": "Email is required"}), 400

    subscribe_data = client.get("subscribes")

    if subscribe_data:
        subscribe_dict = loads(subscribe_data)

        if email in subscribe_dict:
            subscribe_dict[email] = False
            client.set("subscribes", dumps(subscribe_dict))

            return (
                jsonify(
                    {
                        "message": "You have successfully unsubscribed from the newsletter!",
                        "email": email,
                        "subscribed": False,
                    }
                ),
                200,
            )
        else:
            return jsonify({"error": "Email not found in subscriptions"}), 404
    else:
        return jsonify({"error": "No subscriptions found"}), 404


if __name__ == "__main__":
    app.run(debug=True, port=8000)
