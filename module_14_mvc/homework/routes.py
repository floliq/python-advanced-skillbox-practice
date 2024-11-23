from flask import Flask, render_template, request, redirect, url_for
from typing import List

from models import (
    init_db,
    get_all_books,
    DATA,
    add_book,
    get_books_by_author,
    get_book_by_id,
)
from validators import NewBookValidation, SearchFormValidation

app: Flask = Flask(__name__)


@app.route("/books/", methods=["GET"])
def all_books() -> str:
    author = request.args.get("author")
    if author:
        books = get_books_by_author(author)
    else:
        books = get_all_books()
    return render_template("index.html", books=books)


@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id) -> str:
    return render_template("index.html", books=get_book_by_id(book_id))


@app.route("/books/form", methods=["GET", "POST"])
def get_books_form():
    form = NewBookValidation()
    if request.method == "POST":
        if form.validate_on_submit():
            book_title = form.data["book_title"]
            author_name = form.data["author_name"]
            add_book(book_title, author_name)
            return redirect(url_for("all_books"))
    return render_template("add_book.html", form=form)


@app.route("/books/search", methods=["GET", "POST"])
def get_books_search():
    form = SearchFormValidation()
    if request.method == "POST":
        if form.validate_on_submit():
            author_name = form.data["author_name"]
            return redirect(url_for("all_books", author=author_name))
    return render_template("search_author_books.html", form=form)


if __name__ == "__main__":
    init_db(DATA)
    app.config["WTF_CSRF_ENABLED"] = False
    app.run(debug=True)
