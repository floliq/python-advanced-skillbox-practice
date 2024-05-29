"""
Напишите GET-эндпоинт /ps, который принимает на вход аргументы командной строки,
а возвращает результат работы команды ps с этими аргументами.
Входные значения эндпоинт должен принимать в виде списка через аргумент arg.

Например, для исполнения команды ps aux запрос будет следующим:

/ps?arg=a&arg=u&arg=x
"""

from flask import Flask, request
from typing import List
import shlex
import subprocess
import string

app = Flask(__name__)


@app.route("/ps", methods=["GET"])
def ps() -> str:
    arguments: List[str] = request.args.getlist('arg')
    arguments_cleaned = [shlex.quote(s) for s in arguments]
    command_str = f"ps {' '.join(arguments_cleaned)}"
    command = shlex.split(command_str)
    result = subprocess.run(command, capture_output=True)
    if result.returncode != 0:
        return 'Something went wrong', 500
    output = result.stdout.decode()
    return string.Template("<pre>${output}</pre>").substitute(output=output)
# TODO для корректного отображения текста в формате html надо заменять символы <, >, и ", используйте встроенный
#  пакет html, функцию escape, иначе текст может отображаться не так как вы ожидаете, например часть текста
#  отбрасывается или зачеркиваться т.д.


if __name__ == "__main__":
    app.run(debug=True)
