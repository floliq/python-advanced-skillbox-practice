from datetime import datetime

from flask import Blueprint, request, jsonify

from models import session, Book, Student, ReceivingBook

receiving_book_route = Blueprint("receiving_book", __name__)


@receiving_book_route.route("/receiving_books", methods=["POST"])
def receive_book():
    try:
        data = request.get_json()

        book_id = data.get("book_id")
        student_id = data.get("student_id")

        if not book_id or not student_id:
            return jsonify({"error": "book_id и student_id обязательно"}), 400

        book = session.query(Book).filter(Book.id == book_id).first()
        if not book:
            return jsonify({"error": "Указанная вами книга не найдена"}), 404

        if book.count <= 0:
            return jsonify({"error": "Книга не доступна"}), 400

        student = session.query(Student).filter(Student.id == student_id).first()
        if not student:
            return jsonify({"error": "Указанный вами студент не найден"}), 404

        existing_issue = (
            session.query(ReceivingBook)
            .filter(
                ReceivingBook.book_id == book_id,
                ReceivingBook.student_id == student_id,
                ReceivingBook.date_of_return.is_(None),
            )
            .first()
        )

        if existing_issue:
            return jsonify({"error": "Книга уже выдана для данного студента"}), 400

        new_issue = ReceivingBook(
            book_id=book_id,
            student_id=student_id,
            date_of_issue=datetime.now(),
            date_of_return=None,
        )

        book.count -= 1

        session.add(new_issue)
        session.commit()

        response_data = {
            "book_id": new_issue.book_id,
            "student_id": new_issue.student_id,
            "date_of_issue": new_issue.date_of_issue.strftime("%d.%m.%Y %H:%M:%S"),
            "date_of_return": None,
            "count_date_with_book": new_issue.count_date_with_book,
        }

        return jsonify(response_data), 201

    except Exception as e:
        session.rollback()
        return jsonify({"error": f"Произошла ошибка: {str(e)}"}), 500


@receiving_book_route.route("/receiving_books/return", methods=["POST"])
def return_book():
    try:
        data = request.get_json()

        book_id = data.get("book_id")
        student_id = data.get("student_id")

        if not book_id or not student_id:
            return jsonify({"error": "book_id и student_id обязательно"}), 400

        book = session.query(Book).filter(Book.id == book_id).first()
        if not book:
            return jsonify({"error": "Указанная вами книга не найдена"}), 404

        if book.count <= 0:
            return jsonify({"error": "Книга не доступна"}), 400

        student = session.query(Student).filter(Student.id == student_id).first()
        if not student:
            return jsonify({"error": "Указанный вами студент не найден"}), 404

        active_issue = (
            session.query(ReceivingBook)
            .filter(
                ReceivingBook.book_id == book_id,
                ReceivingBook.student_id == student_id,
                ReceivingBook.date_of_return.is_(None),
            )
            .first()
        )

        if not active_issue:
            return jsonify({"error": "Нет выданной книги для данного студента"}), 404

        active_issue.date_of_return = datetime.now()
        book.count += 1

        session.commit()

        response_data = {
            "book_id": active_issue.book_id,
            "student_id": active_issue.student_id,
            "date_of_issue": active_issue.date_of_issue.strftime("%d.%m.%Y %H:%M:%S"),
            "date_of_return": active_issue.date_of_return.strftime("%d.%m.%Y %H:%M:%S"),
            "count_date_with_book": active_issue.count_date_with_book,
        }

        return jsonify(response_data), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": f"Произошла ошибка: {str(e)}"}), 500
