import sqlite3

find_worker_query = """
    SELECT * FROM 'table_effective_manager' WHERE name LIKE ?
"""

delete_worker_query = """
    DELETE FROM 'table_effective_manager' WHERE name LIKE ?
"""

update_worker_query = """
    UPDATE 'table_effective_manager' SET salary = ? WHERE name LIKE ?
"""


def ivan_sovin_the_most_effective(
        cursor: sqlite3.Cursor,
        name: str,
        ivan_salary: int
) -> None:
    cursor.execute(find_worker_query, (f'%{name}%',))
    result = cursor.fetchone()
    if result:
        worker_name, salary = result[1], result[2]
        salary = int(salary * 1.1)
        if ivan_salary < salary:
            cursor.execute(delete_worker_query, (f'%{name}%',))
            print(f'Сотрудник {worker_name} был уволен')
        else:
            cursor.execute(update_worker_query, (salary, f'%{name}%'))
            print(f'Сотруднику {worker_name} подняли зарплату на 10%')


if __name__ == '__main__':
    name: str = input('Введите имя сотрудника: ')
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(find_worker_query, ('Иван Совин',))
        ivan_salary = cursor.fetchone()[2]
        ivan_sovin_the_most_effective(cursor, name, ivan_salary)
        conn.commit()
