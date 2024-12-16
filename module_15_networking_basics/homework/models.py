import sqlite3
from typing import List, Optional, Any


DATA: List[dict] = [{"floor": 1, "guest_num": 2, "beds": 2, "price": 2000}]


class Room:

    def __init__(
        self,
        id: int,
        floor: int,
        guest_num: int,
        beds: int,
        price: int,
        reserved: bool = False,
    ) -> None:
        self.id: int = id
        self.floor: int = floor
        self.guest_num: int = guest_num
        self.beds: int = beds
        self.price: int = price
        self.reserved: bool = reserved

    def to_dict(self) -> dict:
        return {
            "roomId": self.id,
            "floor": self.floor,
            "guestNum": self.guest_num,
            "beds": self.beds,
            "price": self.price,
            "reserved": self.reserved,
        }


def init_db(initial_records) -> None:
    with sqlite3.connect("table_rooms.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            """
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='table_rooms'; 
            """
        )
        exists: Optional[tuple[str,]] = cursor.fetchone()
        # now in `exist` we have tuple with table name if table really exists in DB
        if not exists:
            cursor.executescript(
                """
                CREATE TABLE `table_rooms` (
                    roomId INTEGER PRIMARY KEY AUTOINCREMENT, 
                    floor INTEGER, 
                    guestNum INTEGER,
                    beds INTEGER,
                    price INTEGER,
                    reserved BOOLEAN DEFAULT 0
                )
                """
            )
            cursor.executemany(
                "INSERT INTO `table_rooms` (floor, guestNum, beds, price) VALUES (?, ?, ?, ?)",
                [
                    (item["floor"], item["guest_num"], item["beds"], item["price"])
                    for item in initial_records
                ],
            )


def get_all_rooms() -> List[Room]:
    with sqlite3.connect("table_rooms.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute("SELECT * FROM `table_rooms` WHERE reserved = 0")
        return [Room(*row) for row in cursor.fetchall()]


def get_room(room_id):
    with sqlite3.connect("table_rooms.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM `table_rooms` WHERE roomId = ? AND reserved = 0", (room_id,)
        )
        row = cursor.fetchone()
        return Room(*row) if row else None


def add_room_to_db(floor, guest_num, beds, price):
    with sqlite3.connect("table_rooms.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO `table_rooms` (floor, guestNum, beds, price) VALUES (?, ?, ?, ?)",
            (floor, guest_num, beds, price),
        )
        return cursor.lastrowid


def reserve_room_to_db(room_id):
    with sqlite3.connect("table_rooms.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            "UPDATE `table_rooms` SET reserved = 1 WHERE roomId = ?", (room_id,)
        )
