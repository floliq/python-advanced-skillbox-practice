import sqlite3

with sqlite3.connect('hw_3_database.db') as conn:
  cursor = conn.cursor()

  for i in range(1, 4):
    cursor.execute(f'SELECT COUNT(*) FROM table_{i}')
    count_table = cursor.fetchone()[0]
    print(f'Количество записей в table_{i}: {count_table}')

  cursor.execute('SELECT COUNT(DISTINCT VALUE) FROM table_1')
  count_distinct_table1 = cursor.fetchone()[0]
  print(f'Количество уникальных записей в table1: {count_distinct_table1}')

  cursor.execute('SELECT table_1.value FROM table_1 INTERSECT SELECT table_2.value FROM table_2')
  result = len(cursor.fetchall())
  print(f'Количество записей из table_1, встречающихся в table_2: {result}')

  cursor.execute('SELECT table_1.value FROM table_1 INTERSECT SELECT table_2.value FROM table_2 '
    f'INTERSECT SELECT table_3.value FROM table_3'
  )
  result = len(cursor.fetchall())
  print(f'Количество записей из table_1, встречающихся в table_2 и table_3: {result}')
