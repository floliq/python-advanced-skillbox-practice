import sqlite3

with open('script.sql', 'r') as sql_file:
    sql_script: str = sql_file.read()

with sqlite3.connect('films.db') as conn:
    cursor: sqlite3.Cursor = conn.cursor()
    cursor.executescript(sql_script)
    conn.commit()

