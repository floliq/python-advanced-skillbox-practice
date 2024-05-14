import datetime
import random
import os
import re
from flask import Flask

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOK_FILE = os.path.join(BASE_DIR, 'war_and_peace.txt')

app = Flask(__name__)

CARS = ['Chevrolet', 'Renault', 'Ford', 'Lada']
CATS = ['корниш-рекс', 'русская голубая', 'шотландская вислоухая', 'мейн-кун', 'манчкин']

@app.route('/hello_world')
def hello_world():
    return 'Привет, мир!'


@app.route('/cars')
def print_cars():
    return ', '.join(CARS)


@app.route('/cats')
def random_cat():
    return random.choice(CARS)


@app.route('/get_time/now')
def time_now():
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    return 'Точное время: {}'.format(current_time)


@app.route('/get_time/future')
def time_after_one_hour():
    date = (datetime.datetime.now() + datetime.timedelta(hours=1)).time() 
    current_time_after_hour = date.strftime("%H:%M:%S")
    return 'Точное время через час будет {}'.format(current_time_after_hour)


@app.route('/get_random_word')
def random_word():
    random_word = random.choice(words)
    return random_word


@app.route('/counter')
def counter():
    counter.visits += 1
    return '{}'.format(counter.visits)


counter.visits = 0

if __name__ == '__main__':
    with open(BOOK_FILE, encoding='utf-8') as book:
        text = book.read()
        words = re.findall(r'\b\w+\b', text)
    app.run(debug=True)
