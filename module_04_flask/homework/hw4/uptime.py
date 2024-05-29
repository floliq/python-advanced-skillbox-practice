"""
Напишите GET-эндпоинт /uptime, который в ответ на запрос будет выводить строку вида f"Current uptime is {UPTIME}",
где UPTIME — uptime системы (показатель того, как долго текущая система не перезагружалась).

Сделать это можно с помощью команды uptime.
"""

from flask import Flask

import subprocess

app = Flask(__name__)


@app.route("/uptime", methods=['GET'])
def uptime() -> str:
    result = subprocess.check_output('uptime -p', shell=True).decode('utf-8')
    uptime_data = result.split(' ')
    uptime_data = uptime_data[1:]
    result = ' '.join(uptime_data)
    return f'Current uptime is {result}'


if __name__ == '__main__':
    app.run(debug=True)
