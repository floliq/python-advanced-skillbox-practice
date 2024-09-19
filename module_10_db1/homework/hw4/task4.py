import sqlite3

with sqlite3.connect('hw_4_database.db') as conn:
    cursor = conn.cursor()

    cursor.execute('SELECT COUNT(*) FROM salaries WHERE salary < 5000')
    result = cursor.fetchone()[0]
    print(f'Количество людей, который получают меньше 5000: {result}')

    cursor.execute('SELECT AVG(salary) FROM salaries')
    result = cursor.fetchone()[0]
    print(f'Средняя зарплата: {result}')

    cursor.execute(
        '''
        SELECT AVG(salary) 
        FROM (
            SELECT salary 
            FROM salaries 
            ORDER BY salary 
            LIMIT 2 - (SELECT COUNT(*) FROM salaries) % 2   
            OFFSET (SELECT (COUNT(*) - 1) / 2 FROM salaries) 
        )
        '''
    )
    median_salary = cursor.fetchone()[0]
    print(f'Медианная зарплата: {median_salary}')

    cursor.execute(
        '''
        WITH total_count AS (SELECT COUNT(salary) AS total FROM salaries),
        top_10 AS (
            SELECT SUM(salary) AS top_sum FROM (
                SELECT salary FROM salaries ORDER BY salary DESC LIMIT (SELECT total FROM total_count) * 0.1
            )
        ),
        low_90 AS (
            SELECT SUM(salary) AS low_sum FROM (
                SELECT salary FROM salaries ORDER BY salary ASC LIMIT (SELECT total FROM total_count) * 0.9
            )
        )
        SELECT (SELECT top_sum FROM top_10) AS top_10_sum, 
               (SELECT low_sum FROM low_90) AS low_90_sum;
        '''
    )
    top10, low90 = cursor.fetchone()
    result = round(top10 / low90, 2)
    print(f'Число социального неравенства: {result}')