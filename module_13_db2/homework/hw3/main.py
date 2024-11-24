import datetime
import sqlite3

create_table_query = """
    CREATE TABLE 
    IF NOT EXISTS birds (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100),
        time VARCHAR(100)
    )
"""

insert_query = """
    INSERT INTO birds (name, time) VALUES (?, ?)
"""

check_if_such_bird_already_seen_query = """
    SELECT EXISTS (SELECT * FROM 'birds' WHERE name = ?)
"""


def log_bird(
        cursor: sqlite3.Cursor,
        bird_name: str,
        date_time: str
) -> None:
    cursor.execute(insert_query, (bird_name, date_time))
    print(f'{bird_name} добавлен в журнал')


def check_if_such_bird_already_seen(
        cursor: sqlite3.Cursor,
        bird_name: str
) -> bool:
    cursor.execute(check_if_such_bird_already_seen_query, (bird_name,))
    result = cursor.fetchone()
    return result[0]


if __name__ == "__main__":
    print("Программа помощи ЮНатам v0.1")
    name: str = input("Пожалуйста введите имя птицы\n> ")
    right_now: str = datetime.datetime.utcnow().isoformat()

    with sqlite3.connect("../homework.db") as connection:
        cursor: sqlite3.Cursor = connection.cursor()
        connection.execute(create_table_query)
        if check_if_such_bird_already_seen(cursor, name):
            print("Такую птицу мы уже наблюдали!")
        else:
            log_bird(cursor, name, right_now)
