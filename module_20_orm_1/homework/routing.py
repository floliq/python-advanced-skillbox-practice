from datetime import datetime, timedelta

from flask import Blueprint, request, jsonify

from homework.models import session, Book, ReceivingBook, Student

app_route = Blueprint("route", __name__)


@app_route.route("/books", methods=["GET"])
def get_all_books():
    search_term = request.args.get("title", "").strip()

    if search_term:
        books = session.query(Book).filter(Book.name.ilike(f"%{search_term}%")).all()
    else:
        books = session.query(Book).all()

    books_list = []
    for book in books:
        books_list.append(book.to_json())
    return jsonify(books_list), 200


@app_route.route("/books/debtors", methods=["GET"])
def get_debtors():
    two_weeks_ago_date = datetime.now() - timedelta(days=14)

    debtors_query = (
        session.query(ReceivingBook, Student, Book)
        .select_from(ReceivingBook)
        .join(Student, ReceivingBook.student_id == Student.id)
        .join(Book, ReceivingBook.book_id == Book.id)
        .filter(
            ReceivingBook.date_of_return.is_(None),
            ReceivingBook.date_of_issue < two_weeks_ago_date,
        )
    )

    debtors_list = []
    for record, student, book in debtors_query:
        debtors_list.append(
            {
                "student_id": student.id,
                "student_name": student.name,
                "student_surname": student.surname,
                "student_phone": student.phone,
                "student_email": student.email,
                "book_id": book.id,
                "book_name": book.name,
                "date_of_issue": record.date_of_issue.isoformat(),
                "days_with_book": record.count_date_with_book,
                "date_of_return": (
                    record.date_of_return.isoformat() if record.date_of_return else None
                ),
            }
        )

    return jsonify(debtors_list), 200


@app_route.route("/receiving_books", methods=["POST"])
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
            "id": new_issue.id,
            "book_id": book_id,
            "student_id": student_id,
            "date_of_issue": new_issue.date_of_issue.strftime("%d.%m.%Y %H:%M:%S"),
            "date_of_return": None,
        }

        return jsonify(response_data), 201

    except Exception as e:
        session.rollback()
        return jsonify({"error": f"Произошла ошибка: {str(e)}"}), 500


@app_route.route("/receiving_books/return", methods=["POST"])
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
            "id": active_issue.id,
            "book_id": book_id,
            "student_id": student_id,
            "date_of_issue": active_issue.date_of_issue.strftime("%d.%m.%Y %H:%M:%S"),
            "date_of_return": active_issue.date_of_return.strftime("%d.%m.%Y %H:%M:%S"),
        }
        return jsonify(response_data), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": f"Произошла ошибка: {str(e)}"}), 500
