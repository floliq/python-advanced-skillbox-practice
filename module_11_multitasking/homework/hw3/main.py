import logging
import random
import threading
import time
from typing import List

TOTAL_TICKETS: int = 100
AVAILABLE_TICKETS: int = 10

logging.basicConfig(level=logging.INFO)
logger: logging.Logger = logging.getLogger(__name__)


class Director(threading.Thread):

    def __init__(self, semaphore: threading.Semaphore) -> None:
        super().__init__()
        self.sem: threading.Semaphore = semaphore
        logger.info('Director started work')

    def run(self) -> None:
        global TOTAL_TICKETS, AVAILABLE_TICKETS
        while TOTAL_TICKETS:
            if AVAILABLE_TICKETS < 4:
                with self.sem:
                    tickets = 10 - (AVAILABLE_TICKETS % 10)
                    if tickets > TOTAL_TICKETS:
                        tickets = TOTAL_TICKETS
                    AVAILABLE_TICKETS += tickets
                    TOTAL_TICKETS -= tickets
                    logger.info(f'Director added {tickets} tickets, the total tickets is {TOTAL_TICKETS}')
        logger.info('Director stop work, no tickets left')


class Seller(threading.Thread):

    def __init__(self, semaphore: threading.Semaphore) -> None:
        super().__init__()
        self.sem: threading.Semaphore = semaphore
        self.tickets_sold: int = 0
        logger.info('Seller started work')

    def run(self) -> None:
        global TOTAL_TICKETS
        is_running: bool = True
        while is_running:
            self.random_sleep()
            with self.sem:
                if TOTAL_TICKETS <= 0:
                    break
                self.tickets_sold += 1
                TOTAL_TICKETS -= 1
                logger.info(f'{self.name} sold one;  {TOTAL_TICKETS} left')
        logger.info(f'Seller {self.name} sold {self.tickets_sold} tickets')

    def random_sleep(self) -> None:
        time.sleep(random.randint(0, 1))


def main() -> None:
    semaphore: threading.Semaphore = threading.Semaphore()
    director = Director(semaphore)
    director.start()
    sellers = [director]
    for _ in range(4):
        seller = Seller(semaphore)
        seller.start()
        sellers.append(seller)

    for seller in sellers:
        seller.join()


if __name__ == '__main__':
    main()