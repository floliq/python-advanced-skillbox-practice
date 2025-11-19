from datetime import datetime

from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    DateTime,
    Float,
    Boolean,
    case,
    func,
)
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import sessionmaker, declarative_base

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

    @hybrid_property
    def count_date_with_book(self):
        if self.date_of_return:
            return (self.date_of_return - self.date_of_issue).days
        return (datetime.now() - self.date_of_issue).days

    @count_date_with_book.expression
    def count_date_with_book(cls):
        end_date = case(
            (cls.date_of_return != None, cls.date_of_return), else_=func.now()
        )
        return func.julianday(end_date) - func.julianday(cls.date_of_issue)

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
