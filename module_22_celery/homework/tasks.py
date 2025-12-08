"""
В этом файле будут Celery-задачи
"""

import os
import shutil
from json import loads
from typing import Optional

from celery import Celery, group
from celery.schedules import crontab

from image import blur_image
from mail import send_email
from redis_client import client

app = Celery(
    "tasks", broker="redis://localhost:6379/0", backend="redis://localhost:6379/0"
)


@app.task
def blur_image_task(src_filepath: str, dst_filepath: Optional[str] = None):
    blur_image(src_filename=src_filepath, dst_filename=dst_filepath)
    if os.path.exists(src_filepath):
        os.remove(src_filepath)
    return f"{src_filepath} Image blured and source file removed"


@app.task
def archive_files_task(arch_name: str, file_format: str):
    shutil.make_archive(base_name=arch_name, format=file_format, root_dir=arch_name)
    return "File has been archived successfully"


@app.task
def send_email_task(order_id: str, user_email: str, file_path: str):
    send_email(order_id=order_id, receiver=user_email, filename=file_path)
    return "Email has been sent successfully"


@app.task
def cleanup_directory_task(directory_path: str):
    if os.path.exists(directory_path):
        shutil.rmtree(directory_path)
        return f"Directory removed successfully: {directory_path}"
    return f"Directory does not exist: {directory_path}"


@app.task
def send_subscribe_email_task(user_email: str):
    send_email(order_id="", receiver=user_email)
    return f"Subscribe email for {user_email} has been sent successfully"


@app.task
def weekly_mailing():
    subscribes = client.get("subscribes")

    if subscribes:
        subscribe_dict = loads(subscribes)

        subscribes_emails_tasks = (
            send_subscribe_email_task.si(email)
            for email, value in subscribe_dict.items()
            if value
        )

        task_group = group(subscribes_emails_tasks)
        result = task_group.apply_async()
        return f"group_id {result.id}"


@app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    sender.add_periodic_task(
        crontab(hour="10", minute="00", day_of_week="1"), weekly_mailing.s()
    )
