"""
Каждый лог содержит в себе метку времени, а значит, правильно организовав логирование,
можно отследить, сколько времени выполняется функция.

Программа, которую вы видите, по умолчанию пишет логи в stdout. Внутри неё есть функция measure_me,
в начале и в конце которой пишется "Enter measure_me" и "Leave measure_me".
Сконфигурируйте логгер, запустите программу, соберите логи и посчитайте среднее время выполнения функции measure_me.
"""
import logging
import random
from typing import List
import re
from datetime import datetime

logger = logging.getLogger(__name__)


def get_data_line(sz: int) -> List[int]:
    try:
        logger.info("Enter get_data_line")
        return [random.randint(-(2 ** 31), 2 ** 31 - 1) for _ in range(sz)]
    finally:
        logger.info("Leave get_data_line")


def measure_me(nums: List[int]) -> List[List[int]]:
    logger.info("Enter measure_me")
    results = []
    nums.sort()

    for i in range(len(nums) - 2):
        logger.debug(f"Iteration {i}")
        left = i + 1
        right = len(nums) - 1
        target = 0 - nums[i]
        if i == 0 or nums[i] != nums[i - 1]:
            while left < right:
                s = nums[left] + nums[right]
                if s == target:
                    logger.debug(f"Found {target}")
                    results.append([nums[i], nums[left], nums[right]])
                    logger.debug(
                        f"Appended {[nums[i], nums[left], nums[right]]} to result"
                    )
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    left += 1
                    right -= 1
                elif s < target:
                    logger.debug(f"Increment left (left, right) = {left, right}")
                    left += 1
                else:
                    logger.debug(f"Decrement right (left, right) = {left, right}")

                    right -= 1

    logger.info("Leave measure_me")

    return results


def calculate_average_time():
    with open('logs.txt', 'r') as file:
        logs = file.read()
    start_times = re.findall(r"(\d{2}:\d{2}.\d{3}) - INFO - Enter measure_me", logs)
    end_times = re.findall(r"(\d{2}:\d{2}.\d{3}) - INFO - Leave measure_me", logs)
    zipped_data = list(zip(start_times, end_times))
    work_time = list()
    for start, end in zipped_data:
        start_time = datetime.strptime(start, '%M:%S.%f')
        end_time = datetime.strptime(end, '%M:%S.%f')
        time_function = end_time - start_time
        work_time.append(int(time_function.microseconds / 1000))
    avarage_time = round(sum(work_time) / len(work_time), 3)
    print(f'Среднее время работы функции measute_me: {avarage_time}')


if __name__ == "__main__":
    logging.basicConfig(
        level="INFO",
        filename='logs.txt',
        format='%(asctime)s.%(msecs)03d - %(levelname)s - %(message)s',
        datefmt='%M:%S'
    )
    for it in range(15):
        data_line = get_data_line(10 ** 3)
        measure_me(data_line)
    calculate_average_time()
