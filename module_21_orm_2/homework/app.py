from flask import Flask

from models import Base, engine
from routes.author import author_route
from routes.book import book_route
from routes.receiving_book import receiving_book_route
from routes.student import student_route

app = Flask(__name__)


def create_tables():
    Base.metadata.create_all(engine)


app.register_blueprint(book_route)
app.register_blueprint(author_route)
app.register_blueprint(receiving_book_route)
app.register_blueprint(student_route)


if __name__ == "__main__":
    create_tables()
    app.run(debug=True, port=8000)
