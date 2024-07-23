import json
from flask import Flask, request


app = Flask(__name__)
messages = []


@app.route("/log", methods=["POST"])
def log():
    """
    Записываем полученные логи которые пришли к нам на сервер
    return: текстовое сообщение об успешной записи, статус код успешной работы

    """
    form = request.form
    print(
        f"{form['levelname']} | {form['name']} | {form['asctime']} | {form['lineno']} | {form['message']}"
    )
    messages.append(
        f"{form['levelname']} | {form['name']} | {form['asctime']} | {form['lineno']} | {form['message']}"
    )
    return "OK", 200


@app.route("/logs", methods=["GET"])
def logs():
    """
    Рендерим список полученных логов
    return: список логов обернутый в тег HTML <pre></pre>
    """
    return "<pre>{}</pre>".format("\n".join(messages))


if __name__ == "__main__":
    app.config["WTF_CSRF_ENABLED"] = False
    app.run(debug=True)
