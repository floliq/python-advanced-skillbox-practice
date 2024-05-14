from flask import Flask
from datetime import datetime

WEEK__TUPLE = ('поденельника', 'вторника', 'среды', 'четверга', 'пятницы', 'сУбботы', 'вОскресенья')

app = Flask(__name__)


def get_good(day):
    if day in (0, 1, 4, 6):
        return 'Хорошего'
    return 'Хорошей'


@app.route('/hello-world/<string:name>')
def hello_world(name):
    weekday = datetime.today().weekday()
    day = WEEK__TUPLE[weekday]
    good_text = get_good(weekday)
    return f'Привет, {name}. {good_text} {day}!'


if __name__ == '__main__':
    app.run(debug=True)
