import sqlite3
import threading

import requests
import time

URL = f'https://swapi.dev/api/people/'


def create_db():
    with sqlite3.connect('persons.db') as conn:
        c = conn.cursor()
        c.execute('CREATE TABLE IF NOT EXISTS persons (name TEXT, age TEXT, gender TEXT)')
        conn.commit()


def save_to_db(data):
    if data:
        with sqlite3.connect('persons.db') as conn:
            c = conn.cursor()
            c.execute(f'INSERT INTO persons (name, age, gender) VALUES (?, ?, ?)',
                  (data['name'], data['age'], data['gender']))
            conn.commit()


def request_to_download(url, results):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        result_data = {
            'name': data['name'],
            'age': data['birth_year'],
            'gender': data['gender']
        }
        results.append(result_data)
        save_to_db(result_data)


def download_persons_and_add_to_db(url):
    results = []
    for i in range(1, 21):
        request_to_download('{}{}/'.format(url, i), results)


def check_default_task():
    start = time.time()
    print('Default Task')
    create_db()
    download_persons_and_add_to_db(URL)
    end = time.time()
    result = round(end - start, 3)
    print(f'Result: {result}s')


def check_multithreading_task():
    start = time.time()
    print('Multithreading task')
    threads = []
    results = []
    for i in range(1, 21):
        url = '{}{}/'.format(URL, i)
        thread = threading.Thread(target=request_to_download, args=(url, results))
        thread.start()
        threads.append(thread)
    for thread in threads:
        thread.join()
    end = time.time()
    result = round(end - start, 3)
    print(f'Result: {result}s')



check_default_task()
check_multithreading_task()
