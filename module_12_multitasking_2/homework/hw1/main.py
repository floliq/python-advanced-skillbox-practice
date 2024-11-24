import sqlite3
from concurrent.futures.thread import ThreadPoolExecutor
from multiprocessing import Pool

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
    else:
        print('data is empty')


def request_to_download(url):
    results = []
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
    return results


def get_urls(url):
    return ['{}{}/'.format(url, i) for i in range(1, 21)]


def check_pool_task():
    start = time.time()
    print('Pool Task')
    urls = get_urls(URL)
    with Pool() as pool:
        pool.map(request_to_download, urls)
    end = time.time()
    result = round(end - start, 3)
    print(f'Result: {result}s')


def check_thread_pool_task():
    start = time.time()
    print('Thread Pool Task')
    urls = get_urls(URL)
    with ThreadPoolExecutor() as executor:
        executor.map(request_to_download, urls)
    end = time.time()
    result = round(end - start, 3)
    print(f'Result: {result}s')


create_db()
check_pool_task()
check_thread_pool_task()
