import sqlite3
from dataclasses import dataclass
from typing import Optional, Union, List

BOOKS = [
    {"id": 1, "title": "A Byte of Python", "author": 1},
    {"id": 2, "title": "Moby-Dick; or, The Whale", "author": 2},
    {"id": 3, "title": "War and Peace", "author": 3},
]

AUTHORS = [
    {"id": 1, "first_name": "Chitlur", "last_name": "Swaroop", "middle_name": None},
    {"id": 2, "first_name": "Herman", "last_name": "Melville", "middle_name": None},
    {"id": 3, "first_name": "Leo", "last_name": "Tolstoy", "middle_name": None},
]

DATABASE_NAME = "table_books.db"
BOOKS_TABLE_NAME = "books"
AUTHORS_TABLE_NAME = "authors"


@dataclass
class Author:
    first_name: str
    last_name: str
    middle_name: Optional[str] = None
    id: Optional[int] = None

    def __getitem__(self, item: str) -> Union[int, str]:
        return getattr(self, item)


@dataclass
class Book:
    title: str
    author: int | Author
    id: Optional[int] = None

    def __getitem__(self, item: str) -> Union[int, str]:
        return getattr(self, item)


def init_db(initial_records: List) -> None:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON")
        cursor.execute(
            f"""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='{AUTHORS_TABLE_NAME}';
            """
        )
        exists = cursor.fetchone()
        if not exists:
            cursor.executescript(
                f"""
                CREATE TABLE `{AUTHORS_TABLE_NAME}`(
                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    first_name TEXT NOT NULL,
                    last_name TEXT NOT NULL,
                    middle_name TEXT
                );
                """
            )
            cursor.executemany(
                f"""
                    INSERT INTO `{AUTHORS_TABLE_NAME}`
                    (first_name, last_name, middle_name) VALUES (?, ?, ?)
                    """,
                [
                    (item["first_name"], item["last_name"], item["middle_name"])
                    for item in initial_records[1]
                ],
            )

        cursor.execute(
            f"""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='{BOOKS_TABLE_NAME}';
            """
        )
        exists = cursor.fetchone()
        if not exists:
            cursor.executescript(
                f"""
                CREATE TABLE `{BOOKS_TABLE_NAME}`(
                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    title TEXT NOT NULL,
                    author INTEGER NOT NULL,
                    FOREIGN KEY (author) REFERENCES {AUTHORS_TABLE_NAME}(id) ON DELETE CASCADE
                );
                """
            )
            cursor.executemany(
                f"""
                INSERT INTO `{BOOKS_TABLE_NAME}`
                (title, author) VALUES (?, ?)
                """,
                [(item["title"], item["author"]) for item in initial_records[0]],
            )


def _get_book_obj_from_row(row: tuple) -> Book:
    return Book(
        id=row[0],
        title=row[1],
        author=Author(
            id=row[2], first_name=row[3], last_name=row[4], middle_name=row[5]
        ),
    )


def get_all_books() -> list[Book]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT b.id, b.title, a.id, a.first_name, a.last_name, a.middle_name "
            f"FROM `{BOOKS_TABLE_NAME}` as b "
            f"JOIN `{AUTHORS_TABLE_NAME}` as a "
            f"ON a.id = b.author"
        )
        all_books = cursor.fetchall()
        return [_get_book_obj_from_row(row) for row in all_books]


def add_book(book: Book) -> Book:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            INSERT INTO `{BOOKS_TABLE_NAME}` 
            (title, author) VALUES (?, ?)
            """,
            (book.title, book.author),
        )
        book.id = cursor.lastrowid
        return book


def get_book_by_id(book_id: int) -> Optional[Book]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT b.id, b.title, a.id, a.first_name, a.last_name, a.middle_name "
            f"FROM `{BOOKS_TABLE_NAME}` as b "
            f"JOIN `{AUTHORS_TABLE_NAME}` as a "
            f"ON a.id = b.author WHERE b.id = ?",
            (book_id,),
        )
        book = cursor.fetchone()
        if book:
            return _get_book_obj_from_row(book)


def update_book_by_id(id: int, book: Book) -> None:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            UPDATE {BOOKS_TABLE_NAME}
            SET title = ?, author = ?
            WHERE id = ?
            """,
            (book.title, book.author, id),
        )
        conn.commit()


def delete_book_by_id(book_id: int) -> None:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            DELETE FROM {BOOKS_TABLE_NAME}
            WHERE id = ?
            """,
            (book_id,),
        )
        conn.commit()


def get_book_by_title(book_title: str) -> Optional[Book]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT b.id, b.title, a.id, a.first_name, a.last_name, a.middle_name "
            f"FROM `{BOOKS_TABLE_NAME}` as b "
            f"JOIN `{AUTHORS_TABLE_NAME}` as a "
            f"ON a.id = b.author WHERE title = ?",
            (book_title,),
        )
        book = cursor.fetchone()
        if book:
            return _get_book_obj_from_row(book)


def _get_author_obj_from_row(row: tuple) -> Author:
    return Author(id=row[0], first_name=row[1], last_name=row[2], middle_name=row[3])


def get_all_authors() -> list[Author]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM `{AUTHORS_TABLE_NAME}`")
        all_authors = cursor.fetchall()
        return [_get_author_obj_from_row(row) for row in all_authors]


def add_author(author: Author) -> Author:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            INSERT INTO `{AUTHORS_TABLE_NAME}` 
            (first_name, last_name, middle_name) VALUES (?, ?, ?)
            """,
            (author.first_name, author.last_name, author.middle_name),
        )
        author.id = cursor.lastrowid
        return author


def get_author_by_id(author_id: int) -> Optional[Author]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            SELECT * FROM `{AUTHORS_TABLE_NAME}` WHERE id = ?
            """,
            (author_id,),
        )
        author = cursor.fetchone()
        if author:
            return _get_author_obj_from_row(author)


def update_author_by_id(id: int, author: Author) -> None:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            UPDATE {AUTHORS_TABLE_NAME}
            SET first_name = ?, last_name = ?, middle_name = ?
            WHERE id = ?
            """,
            (author.first_name, author.last_name, author.middle_name, id),
        )
        conn.commit()


def delete_author_by_id(author_id: int) -> None:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON")
        cursor.execute(
            f"""
            DELETE FROM {AUTHORS_TABLE_NAME}
            WHERE id = ?
            """,
            (author_id,),
        )
        conn.commit()
