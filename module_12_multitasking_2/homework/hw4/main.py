import logging
import multiprocessing
import time
from datetime import datetime
from threading import Thread
import requests

URL = 'http://127.0.0.1:8080/timestamp/'

logging.basicConfig(
    filename='logs.log',
    format='%(message)s',
    level=logging.INFO
)

logger = logging.getLogger(__name__)


def log_writer(queue):
    while True:
        log_entry = queue.get()
        if log_entry is None:
            break
        logger.info(log_entry)


def get_timestamp():
    for _ in range(20):
        current_timestamp = datetime.now().timestamp()
        data = requests.get('{}/{}'.format(URL,current_timestamp))
        if data.status_code == 200:
            log_entry = f"{current_timestamp} {data.text}"
            queue.put(log_entry)
            time.sleep(1)


if __name__ == '__main__':
    print('Program has been started')
    start = time.time()

    queue = multiprocessing.Queue()
    log_process = multiprocessing.Process(target=log_writer, args=(queue,))
    log_process.start()

    threads = [Thread(target=get_timestamp) for _ in range(10)]
    for thread in threads:
        thread.start()
        time.sleep(1)
    for thread in threads:
        thread.join()
    queue.put(None)
    log_process.join()
    end = time.time()
    result = end - start
    print(f'Time of execution: {result}')
