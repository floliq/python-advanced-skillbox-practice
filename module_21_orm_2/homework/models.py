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
    Date,
    ForeignKey,
    select,
)
from sqlalchemy.ext.associationproxy import association_proxy
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import sessionmaker, declarative_base, backref, relationship

engine = create_engine("sqlite:///database.db", echo=True)
Session = sessionmaker(bind=engine)
session = Session()

Base = declarative_base()


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    count = Column(Integer, default=1)
    release_date = Column(Date, nullable=False)
    author_id = Column(
        Integer, ForeignKey("authors.id", ondelete="CASCADE"), nullable=False
    )

    author = relationship(
        "Author",
        backref=backref("books", cascade="all, delete-orphan", lazy="selectin"),
        passive_deletes=True,
    )

    students = relationship(
        "ReceivingBook",
        back_populates="book",
        cascade="all, delete-orphan",
        lazy="dynamic",
        passive_deletes=True,
    )

    student_associations = association_proxy("students", "student")

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class Author(Base):
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    surname = Column(String(100), nullable=False)

    @hybrid_property
    def total_available_books(self):
        if not self.books:
            return 0
        return sum(book.count for book in self.books)

    @total_available_books.expression
    def total_available_books(cls):
        return (
            select(func.coalesce(func.sum(Book.count), 0))
            .where(Book.author_id == cls.id)
            .label("total_available_books")
        )


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String(), nullable=False)
    surname = Column(String(), nullable=False)
    phone = Column(String(), nullable=False)
    email = Column(String(), nullable=False)
    average_score = Column(Float(), nullable=False)
    scholarship = Column(Boolean(), nullable=False)

    books = relationship(
        "ReceivingBook",
        back_populates="student",
        cascade="all, delete-orphan",
        lazy="selectin",
        passive_deletes=True,
    )

    book_associations = association_proxy("books", "book")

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

    book_id = Column(Integer, ForeignKey("books.id"), primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"), primary_key=True)
    date_of_issue = Column(DateTime(), default=datetime.now)
    date_of_return = Column(DateTime())

    student = relationship("Student", back_populates="books", lazy="joined")
    book = relationship("Book", back_populates="students", lazy="joined")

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
