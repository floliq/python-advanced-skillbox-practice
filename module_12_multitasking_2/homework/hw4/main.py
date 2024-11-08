import logging
import time
from datetime import datetime
from threading import Thread
import requests

URL = 'http://127.0.0.1:8080/timestamp/'

logging.basicConfig(
    filename='logs.log',
    format='%(threadName)s %(message)s',
    level=logging.INFO
)

logger = logging.getLogger(__name__)


def get_timestamp():
    for _ in range(20):
        current_timestamp = datetime.now().timestamp()
        result = requests.get('{}/{}'.format(URL,current_timestamp))
        if result.status_code == 200:
            logger.info(f'{current_timestamp} {result.text}')
            # TODO Сейчас записи пишут в лог (в файл) каждый раз при поступлении новой записи, а это противоречит заданию.
            #  Воркер пусть складывает всё в очередь (это специальный объект класса Queue из библиотеки multiproceccing). После
            #  завершения работы всех воркеров надо ОДИН раз записать всё, что накоплено в очереди в файл лога.

        time.sleep(1)


if __name__ == '__main__':
    print('Program has been started')
    start = time.time()
    threads = [Thread(target=get_timestamp) for _ in range(10)]
    for thread in threads:
        thread.start()
        time.sleep(1)
    for thread in threads:
        thread.join()
    end = time.time()
    result = end - start
    print(f'Time of execution: {result}')
