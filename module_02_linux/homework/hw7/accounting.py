from flask import Flask
import datetime

app = Flask(__name__)

storage = {}


def check_date(year, month, day):
    try:
        datetime.datetime(year, month, day)
        return True
    except ValueError:
        return False


@app.route("/add/<date>/<int:number>")
def add(date: str, number: int):
    try:
        if len(date) != 8:
            raise ValueError()
        year = int(date[:4])
        month = int(date[4:6])
        day = int(date[6:8])
        if check_date(year, month, day):
            storage.setdefault(year, {}).setdefault(month, 0)
            storage[year][month] += number
            return f'Запись данных прошла успешно<br>{storage}'
        else:
            return 'Ошибка! Не удалось записать данные'
    except ValueError:
        return 'Неверно введенные данные'


@app.route("/calculate/<int:year>")
def calculate_year(year: int):
    total_money = 0
    try:
        for money in storage[year].values():
            total_money += money
        return f'Расходы за {year} год составляют {total_money}'
    except KeyError:
        return f'Не удалось получить расходы за {year} год'


@app.route("/calculate/<int:year>/<int:month>")
def calculate_month(year: int, month: int):
    try:
        money = storage[year][month]
        return f'Расходы за {month} месяц и {year} год составляют {money}'
    except KeyError:
        return f'Не получилось получить расходы за {month} месяц и {year} год'


if __name__ == "__main__":
    app.run(debug=True)
