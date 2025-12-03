from datetime import datetime, timedelta

from flask import Blueprint, request, jsonify

from models import session, Book, ReceivingBook, Student

book_route = Blueprint("book", __name__)


@book_route.route("/books", methods=["GET"])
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


@book_route.route("/books/debtors", methods=["GET"])
def get_debtors():
    two_weeks_ago_date = datetime.now() - timedelta(days=14)

    debtors_query = (
        session.query(ReceivingBook)
        .join(Student)
        .join(Book)
        .filter(
            ReceivingBook.date_of_return.is_(None),
            ReceivingBook.date_of_issue < two_weeks_ago_date,
        )
    )

    debtors_list = []
    for record in debtors_query:
        debtors_list.append(
            {
                "student_id": record.student.id,
                "student_name": record.student.name,
                "student_surname": record.student.surname,
                "student_phone": record.student.phone,
                "student_email": record.student.email,
                "book_id": record.book.id,
                "book_name": record.book.name,
                "date_of_issue": record.date_of_issue.isoformat(),
                "days_with_book": record.count_date_with_book,
                "date_of_return": (
                    record.date_of_return.isoformat() if record.date_of_return else None
                ),
            }
        )

    return jsonify(debtors_list), 200
