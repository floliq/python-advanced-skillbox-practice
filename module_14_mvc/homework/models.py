import sqlite3
from typing import Any, Optional, List

DATA: List[dict] = [
    {"id": 0, "title": "A Byte of Python", "author": "Swaroop C. H.", "views_count": 0},
    {
        "id": 1,
        "title": "Moby-Dick; or, The Whale",
        "author": "Herman Melville",
        "views_count": 0,
    },
    {"id": 3, "title": "War and Peace", "author": "Leo Tolstoy", "views_count": 0},
]

ADD_BOOK_QUERY = """
    INSERT INTO `table_books`
    (title, author, views_count) VALUES (?, ?, ?)
"""

GET_BOOKS_QUERY = """
    SELECT * from `table_books`
"""

UPDATE_COUNT_QUERY = """
    UPDATE `table_books` SET views_count = views_count + 1
"""


class Book:

    def __init__(self, id: int, title: str, author: str, views_count: int) -> None:
        self.id: int = id
        self.title: str = title
        self.author: str = author
        self.views_count: int = views_count

    def __getitem__(self, item: str) -> Any:
        return getattr(self, item)


def init_db(initial_records: List[dict]) -> None:
    with sqlite3.connect("table_books.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            """
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='table_books'; 
            """
        )
        exists: Optional[tuple[str,]] = cursor.fetchone()
        # now in `exist` we have tuple with table name if table really exists in DB
        if not exists:
            cursor.executescript(
                """
                CREATE TABLE `table_books` (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    title TEXT, 
                    author TEXT,
                    views_count INTEGER DEFAULT 0
                )
                """
            )
            cursor.executemany(
                ADD_BOOK_QUERY,
                [
                    (item["title"], item["author"], item["views_count"])
                    for item in initial_records
                ],
            )


def get_all_books() -> List[Book]:
    with sqlite3.connect("table_books.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(UPDATE_COUNT_QUERY)
        cursor.execute(GET_BOOKS_QUERY)
        return [Book(*row) for row in cursor.fetchall()]


def get_books_by_author(author) -> List[Book]:
    with sqlite3.connect("table_books.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            "{} WHERE author LIKE ?".format(UPDATE_COUNT_QUERY), (f"%{author}%",)
        )
        cursor.execute(
            "{} WHERE author LIKE ?".format(GET_BOOKS_QUERY), (f"%{author}%",)
        )
        return [Book(*row) for row in cursor.fetchall()]


def get_book_by_id(book_id) -> List[Book]:
    with sqlite3.connect("table_books.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute("{} WHERE id = ?".format(UPDATE_COUNT_QUERY), (book_id,))
        cursor.execute("{} WHERE id = ?".format(GET_BOOKS_QUERY), (book_id,))
        return [Book(*row) for row in cursor.fetchall()]


def add_book(book, author) -> None:
    with sqlite3.connect("table_books.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(ADD_BOOK_QUERY, (book, author, 0))
