from flask import Flask

app = Flask(__name__)


@app.route("/max_number/<path:numbers>")
def max_number(numbers):
    numbers = numbers.split('/')
    try:
        numbers = list(map(int, numbers))
    except ValueError:
        return 'В пути указано не число'
    max_num = max(numbers)
    return f'Максимальное число <i>{max_num}</i>'


if __name__ == "__main__":
    app.run(debug=True)
