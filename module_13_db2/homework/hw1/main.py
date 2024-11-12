import sqlite3

sql_query = """
    SELECT *
    FROM 'table_truck_with_vaccine'
    WHERE temperature_in_celsius NOT BETWEEN 16 AND 20 AND truck_number = ?
    ORDER BY timestamp
"""


def check_if_vaccine_has_spoiled(
        cursor: sqlite3.Cursor,
        truck_number: str
) -> bool:
    cursor.execute(sql_query, (truck_number, ))
    result = cursor.fetchall()
    if len(result) >= 3:
        return True
    return False


if __name__ == '__main__':
    truck_number: str = input('Введите номер грузовика: ')
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        spoiled: bool = check_if_vaccine_has_spoiled(cursor, truck_number)
        print('Испортилась' if spoiled else 'Не испортилась')
        conn.commit()
