import csv
import io
from datetime import datetime

from flask import Blueprint, jsonify, request
from sqlalchemy import select, func

from models import session, Student, Book, ReceivingBook, Author
from utils.get_students_csv import get_students_csv

student_route = Blueprint("student", __name__)


@student_route.route("/students/average_books", methods=["GET"])
def average_books_by_students():
    try:
        today = datetime.now()
        first_day_of_month = today.replace(
            day=1, hour=0, minute=0, second=0, microsecond=0
        )

        books_per_student_subquery = (
            session.query(
                ReceivingBook.student_id,
                func.count(ReceivingBook.book_id).label("books_count"),
            )
            .filter(
                ReceivingBook.date_of_issue >= first_day_of_month,
                ReceivingBook.date_of_issue <= today,
            )
            .group_by(ReceivingBook.student_id)
            .subquery()
        )

        average_books = session.query(
            func.avg(books_per_student_subquery.c.books_count)
        ).scalar()

        return jsonify({"average_books_per_student": average_books}), 200

    except Exception as e:
        return jsonify({"error": f"Произошла ошибка: {str(e)}"}), 500


@student_route.route("/students/top_book", methods=["GET"])
def top_book_by_top_students():
    try:
        top_students_subquery = (
            session.query(Student.id).filter(Student.average_score > 4.0).subquery()
        )

        top_book_result = (
            session.query(
                Book,
                Author.name.label("author_name"),
                Author.surname.label("author_surname"),
                func.count(ReceivingBook.book_id).label("borrow_count"),
            )
            .join(ReceivingBook, ReceivingBook.book_id == Book.id)
            .join(Author, Author.id == Book.author_id)
            .filter(ReceivingBook.student_id.in_(select(top_students_subquery.c.id)))
            .group_by(Book.id)
            .order_by(func.count(ReceivingBook.book_id).desc())
            .first()
        )

        if not top_book_result:
            return (
                jsonify(
                    {
                        "message": "Нет данных о книгах, взятых студентами с средним баллом > 4.0"
                    }
                ),
                404,
            )

        book, author_name, author_surname, borrow_count = top_book_result

        result = {
            "book_id": book.id,
            "book_name": book.name,
            "author_id": book.author_id,
            "author_name": f"{author_name} {author_surname}",
            "total_borrows": borrow_count,
            "count": book.count,
            "release_date": (
                book.release_date.isoformat() if book.release_date else None
            ),
        }

        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": f"Произошла ошибка: {str(e)}"}), 500


@student_route.route("/students/top_readers", methods=["GET"])
def top_readers_this_year():
    try:
        current_year = datetime.now().year

        top_readers = (
            session.query(
                Student, func.count(ReceivingBook.student_id).label("books_borrowed")
            )
            .join(ReceivingBook, ReceivingBook.student_id == Student.id)
            .filter(func.extract("year", ReceivingBook.date_of_issue) == current_year)
            .group_by(Student.id)
            .order_by(func.count(ReceivingBook.student_id).desc())
            .limit(10)
            .all()
        )

        if not top_readers:
            return (
                jsonify(
                    {"message": "Нет данных о студентах, взявших книги в этом году"}
                ),
                404,
            )

        result = []
        for student, books_count in top_readers:
            result.append(
                {
                    "id": student.id,
                    "name": student.name,
                    "surname": student.surname,
                    "email": student.email,
                    "phone": student.phone,
                    "average_score": student.average_score,
                    "scholarship": student.scholarship,
                    "books_borrowed_this_year": books_count,
                }
            )

        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": f"Произошла ошибка: {str(e)}"}), 500


@student_route.route("/students/<int:student_id>/recommendation", methods=["GET"])
def def_unread_books_by_student(student_id: int):
    try:
        student = session.query(Student).filter(Student.id == student_id).first()
        if not student:
            return jsonify({"error": "Студент не найден"}), 404

        read_authors_subquery = (
            session.query(Book.author_id)
            .join(ReceivingBook, ReceivingBook.book_id == Book.id)
            .filter(ReceivingBook.student_id == student.id)
            .distinct()
            .subquery()
        )

        read_books_subquery = (
            session.query(ReceivingBook.book_id)
            .filter(ReceivingBook.student_id == student.id)
            .distinct()
            .subquery()
        )

        recommended_books = (
            session.query(Book)
            .join(Author, Author.id == Book.author_id)
            .filter(
                Book.author_id.in_(select(read_authors_subquery.c.author_id)),
                ~Book.id.in_(select(read_books_subquery.c.book_id)),
                Book.count > 0,
            )
            .all()
        )

        books_list = []
        for book in recommended_books:
            books_list.append(
                {
                    "book_id": book.id,
                    "book_name": book.name,
                    "author_id": book.author_id,
                    "author_name": f"{book.author.name} {book.author.surname}",
                    "available_count": book.count,
                    "release_date": (
                        book.release_date.isoformat() if book.release_date else None
                    ),
                }
            )

        return jsonify(books_list), 200

    except Exception as e:
        return jsonify({"error": f"Произошла ошибка: {str(e)}"}), 500


@student_route.route("/students/upload", methods=["POST"])
def upload_students_csv():
    try:
        if "file" not in request.files:
            return jsonify({"error": "Файл не был отправлен"}), 400

        file = request.files["file"]

        if file.filename == "":
            return jsonify({"error": "Файл не выбран"}), 400

        if not file.filename.lower().endswith(".csv"):
            return jsonify({"error": "Файл должен быть в формате CSV"}), 400

        stream = io.StringIO(file.stream.read().decode("UTF8"), newline=None)

        students_data = get_students_csv(stream)

        if not students_data:
            return jsonify({"error": "CSV файл не содержит данных"}), 400

        session.bulk_insert_mappings(Student, students_data)
        session.commit()

        return (
            jsonify(
                {
                    "message": f"Успешно добавлено {len(students_data)} студентов",
                    "count": len(students_data),
                }
            ),
            201,
        )

    except Exception as e:
        session.rollback()
        return (
            jsonify({"error": f"Произошла ошибка при обработке файла: {str(e)}"}),
            500,
        )
