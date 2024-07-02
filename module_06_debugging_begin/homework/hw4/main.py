"""
Ваш коллега, применив JsonAdapter из предыдущей задачи, сохранил логи работы его сайта за сутки
в файле skillbox_json_messages.log. Помогите ему собрать следующие данные:

1. Сколько было сообщений каждого уровня за сутки.
2. В какой час было больше всего логов.
3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
4. Сколько сообщений содержит слово dog.
5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
"""
from collections import defaultdict
from typing import Dict
import json
import subprocess
import itertools

with open('skillbox_json_messages.log', 'r') as file:
    logs = [json.loads(line) for line in file.readlines()]


def task1() -> Dict[str, int]:
    """
    1. Сколько было сообщений каждого уровня за сутки.
    @return: словарь вида {уровень: количество}
    """
    logs_types = {'DEBUG', 'INFO', 'WARNING', 'ERROR'}
    count_logs = dict()
    for log_type in logs_types:
        cmd = ['grep', '-c', f'{log_type}', 'skillbox_json_messages.log']
        result = subprocess.run(cmd ,capture_output=True, text=True)
        output = result.stdout.strip()
        count_logs[log_type] = int(output)
    return count_logs


def task2() -> int:
    """
    2. В какой час было больше всего логов.
    @return: час
    """
    logs_by_hour = dict()
    for hour, log_group in itertools.groupby(logs, key=lambda key: key["time"].split(':')[0]):
        logs_by_hour[hour] = len(list(log_group))
    return max(logs_by_hour, key=logs_by_hour.get)


def task3() -> int:
    """
    3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
    @return: количество логов
    """
    cmd = ['grep', '-c', '"time": "05:[0-1][0-9]:[0-5][0-9]", "level": "CRITICAL"', 'skillbox_json_messages.log']
    result = subprocess.run(cmd, capture_output=True, text=True)
    output = int(result.stdout.strip())
    return output


def task4() -> int:
    """
    4. Сколько сообщений содержат слово dog.
    @return: количество сообщений
    """
    cmd = ['grep', '-c', 'dog', 'skillbox_json_messages.log']
    result = subprocess.run(cmd, capture_output=True, text=True)
    output = int(result.stdout.strip())
    return output


def task5() -> str:
    """
    5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
    @return: слово
    """
    warnings = [log['message'] for log in logs if log['level'] == 'WARNING']
    words_count = defaultdict(int)
    for message in warnings:
        for word in message.split():
            words_count[word] += 1
    result = max(words_count, key=words_count.get)
    return result


if __name__ == '__main__':
    tasks = (task1, task2, task3, task4, task5)
    for i, task_fun in enumerate(tasks, 1):
        task_answer = task_fun()
        print(f'{i}. {task_answer}')
