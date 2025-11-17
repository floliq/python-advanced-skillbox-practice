import multiprocessing
import time
from multiprocessing.pool import ThreadPool

import requests

# import logging

# logging.basicConfig(level=logging.DEBUG)

results = []


def check_time(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        total = end_time - start_time
        results.append(total)
        return result

    return wrapper


class AuthorClient:
    URL: str = "http://127.0.0.1:8000/api/authors"
    TIMEOUT: int = 5

    def __init__(self):
        self.session = requests.Session()

    def get_all_authors(self, session: bool):
        if session:
            response = self.session.get(self.URL, timeout=self.TIMEOUT)
        else:
            response = requests.get(self.URL, timeout=self.TIMEOUT)
        return response.json()

    def get_author_by_id(self, id: int, session: bool):
        if session:
            response = self.session.get(
                "{}/{}".format(self.URL, id), timeout=self.TIMEOUT
            )
        else:
            response = requests.get("{}/{}".format(self.URL, id), timeout=self.TIMEOUT)
        return response.json()

    def add_new_author(self, data: dict, session: bool):
        if session:
            response = self.session.post(self.URL, json=data, timeout=self.TIMEOUT)
        else:
            response = requests.post(self.URL, json=data, timeout=self.TIMEOUT)
        if response.status_code == 201:
            return response.json()
        else:
            raise ValueError(f"Error: {response.json()}")

    def delete_author(self, id: int, session: bool):
        if session:
            response = self.session.delete(
                "{}/{}".format(self.URL, id), timeout=self.TIMEOUT
            )
        else:
            response = requests.delete(
                "{}/{}".format(self.URL, id), timeout=self.TIMEOUT
            )
        return response.json()


class PerformanceTester:

    @check_time
    def many_requests_test(self, number, session: bool):
        for i in range(number):
            client.get_author_by_id(1, session)

    @check_time
    def many_requests_test_thread(self, number, session: bool):
        pool = ThreadPool(processes=multiprocessing.cpu_count())
        pool.map(lambda x: client.get_author_by_id(1, session), range(number))
        pool.close()
        pool.join()


if __name__ == "__main__":
    tester = PerformanceTester()
    client = AuthorClient()

    print("GET без Threading и без сессии")
    tester.many_requests_test(10, False)
    tester.many_requests_test(100, False)
    tester.many_requests_test(1000, False)
    print(f"10 запросов: {results[0]}")
    print(f"100 запросов: {results[1]}")
    print(f"1000 запросов: {results[2]}")

    print("\nGET без Threading и с сессией")
    tester.many_requests_test(10, True)
    tester.many_requests_test(100, True)
    tester.many_requests_test(1000, True)
    print(f"10 запросов: {results[3]}")
    print(f"100 запросов: {results[4]}")
    print(f"1000 запросов: {results[5]}")

    print("\nGET с Threading и без сессии")
    tester.many_requests_test_thread(10, False)
    tester.many_requests_test_thread(100, False)
    tester.many_requests_test_thread(1000, False)
    print(f"10 запросов: {results[6]}")
    print(f"100 запросов: {results[7]}")
    print(f"1000 запросов: {results[8]}")

    print("\nGET с Threading и с сессией")
    tester.many_requests_test_thread(10, True)
    tester.many_requests_test_thread(100, True)
    tester.many_requests_test_thread(1000, True)
    print(f"10 запросов: {results[9]}")
    print(f"100 запросов: {results[10]}")
    print(f"1000 запросов: {results[11]}")
