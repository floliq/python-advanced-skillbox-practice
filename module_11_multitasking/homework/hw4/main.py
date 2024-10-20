import logging
from queue import PriorityQueue
import threading
import time
import random

logger = logging.getLogger(__name__)
logging.basicConfig(level='INFO')
semaphore = threading.Semaphore()


class Task:
    def __init__(self):
        self.priority = random.randint(1, 10)
        self.sleep = random.random()

    def __lt__(self, other):
        return self.priority < other.priority

    def work(self):
        time.sleep(self.sleep)
        logger.info(f'f">running {Task.__name__}(priority={self.priority}).\tsleep({self.sleep})"')


class Producer(threading.Thread):
    def __init__(self, queue):
        super().__init__()
        self.queue = queue
        logger.info("Producer Running")

    def run(self):
        with semaphore:
            for i in range(10):
                task = Task()
                self.queue.put((task.priority, task))
        self.queue.join()
        logger.info("Producer Done")


class Consumer(threading.Thread):
    def __init__(self, queue):
        super().__init__()
        self.queue = queue
        logger.info("Consumer Running")

    def run(self):
        with semaphore:
            while not self.queue.empty():
                self.queue.get()[1].work()
                self.queue.task_done()
            logger.info("Consumer Done")


def main() -> None:
    queue = PriorityQueue()
    producer = Producer(queue)
    consumer = Consumer(queue)

    producer.start()
    consumer.start()
    producer.join()
    consumer.join()


if __name__ == '__main__':
    main()