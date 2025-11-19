from datetime import datetime, timedelta

from flask import Flask, jsonify, request
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.util import hybridproperty

app = Flask(__name__)
engine = create_engine("sqlite:///database.db")
Session = sessionmaker(bind=engine)
session = Session()

Base = declarative_base()


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    name = Column(String(), nullable=False)
    count = Column(Integer, default=1)
    release_date = Column(DateTime(), nullable=False)
    author_id = Column(Integer, nullable=False)

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class Author(Base):
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True)
    name = Column(String(), nullable=False)
    surname = Column(String(), nullable=False)


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String(), nullable=False)
    surname = Column(String(), nullable=False)
    phone = Column(String(), nullable=False)
    email = Column(String(), nullable=False)
    average_score = Column(Float(), nullable=False)
    scholarship = Column(Boolean(), nullable=False)

    @classmethod
    def get_students_with_scholarship(cls):
        return session.query(Student).filter(cls.scholarship == True).all()

    @classmethod
    def get_students_above_score(cls, score):
        return session.query(Student).filter(cls.average_score > score).all()

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class ReceivingBook(Base):
    __tablename__ = "receiving_books"

    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, nullable=True)
    student_id = Column(Integer, nullable=True)
    date_of_issue = Column(DateTime(), nullable=False)
    date_of_return = Column(DateTime())

    @hybridproperty
    def count_date_with_book(self):
        if self.date_of_return:
            return (self.date_of_return - self.date_of_issue).days
        return (datetime.now() - self.date_of_issue).days

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


@app.before_request
def before_request_func():
    Base.metadata.create_all(engine)


@app.route("/books", methods=["GET"])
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


@app.route("/books/debtors", methods=["GET"])
def get_debtors():
    two_weeks_ago_date = datetime.now() - timedelta(days=14)
    # TODO Не задумывались, почему бы не использовать в запросе гибридное свойство? Пробовали его применить?
    #  Чтобы в запросе использовать гибридное свойство (с целью получить все данные не прибегая к python, а просто
    #  одним запросом) и нужно добавить в модель ReceivingBook и так называемое "выражение" (expression) - см. пример
    #  кода выражения (возможно он не согласован с вашим проектом - это просто пример, а не готовый код)
    #     @count_date_with_book.expression
    #     def count_date_with_book(cls):
    #         """Количество дней, которое читатель держит/держал книгу у себя"""
    #         end_date = sqlalchemy.case(
    #             (cls.date_of_return != None, cls.date_of_return),
    #             else_=sqlalchemy.func.now()
    #         )
    #         return sqlalchemy.func.julianday(end_date) - sqlalchemy.func.julianday(cls.date_of_issue)
    debtors_records = (
        session.query(ReceivingBook)
        .filter(
            ReceivingBook.date_of_return.is_(None),
            ReceivingBook.date_of_issue < two_weeks_ago_date,
        )
        .all()
    )
    # TODO удобно джойнить две таблицы, чтобы получить все данные одним запросом

    debtors_list = []
    for record in debtors_records:
        student = session.query(Student).filter(Student.id == record.student_id).first()
        book = session.query(Book).filter(Book.id == record.book_id).first()

        if student and book:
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
                    "date_of_return": record.date_of_return,
                }
            )

    return jsonify(debtors_list), 200


@app.route("/receiving_books", methods=["POST"])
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


@app.route("/receiving_books/return", methods=["POST"])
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


if __name__ == "__main__":
    app.run(debug=True, port=8000)
