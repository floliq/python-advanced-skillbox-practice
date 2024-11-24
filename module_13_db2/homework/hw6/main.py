import sqlite3
from datetime import datetime

import random

delete_schedule_query = """
    DELETE FROM 'table_friendship_schedule'
"""

get_schedule_data_query = """
    SELECT * FROM 'table_friendship_schedule'
"""

get_employees_data_query = """
    SELECT * FROM 'table_friendship_employees'
"""

insert_new_schedule_query = """
    INSERT INTO 'table_friendship_schedule' (employee_id, date) VALUES (?, ?)
"""

WEEK = {
    0: 'футбол',
    1: 'хоккей',
    2: 'шахматы',
    3: 'SUP сёрфинг',
    4: 'бокс',
    5: 'Dota2',
    6: 'шах-бокс'
}


def get_schedule(cursor: sqlite3.Cursor):
    days = cursor.execute(get_schedule_data_query)
    result = days.fetchall()
    days_week = []
    for date in result:
        day = datetime.strptime(date[1], '%Y-%m-%d')
        days_week.append((day.weekday(), date[0], date[1]))
    return days_week


def get_new_schedule(schedule, employees):
    new_schedule = []
    for work_day in schedule:
        id_emp = work_day[1]
        weekday = work_day[0]
        print(WEEK[weekday])
        print(employees[id_emp - 1][2])
        if WEEK[weekday] == employees[id_emp - 1][2]:
            while True:
                new_worker = random.choice(employees)
                if WEEK[weekday] != new_worker[2]:
                    new_schedule.append((new_worker[0], work_day[2]))
                    break
        else:
            new_schedule.append((id_emp, work_day[2]))
    return new_schedule



def update_work_schedule(cursor: sqlite3.Cursor) -> None:
    schedule = get_schedule(cursor)
    employees = cursor.execute(get_employees_data_query).fetchall()
    cursor.execute(delete_schedule_query)
    new_schedule = get_new_schedule(schedule, employees)
    cursor.executemany(insert_new_schedule_query, new_schedule)


if __name__ == '__main__':
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        update_work_schedule(cursor)
        conn.commit()
