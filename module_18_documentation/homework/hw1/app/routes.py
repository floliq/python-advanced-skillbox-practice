from flasgger import APISpec, Swagger, swag_from
from flask import Flask, request
from flask_restful import Api, Resource
from marshmallow import ValidationError
from apispec.ext.marshmallow import MarshmallowPlugin
from apispec_webframeworks.flask import FlaskPlugin
from werkzeug.serving import WSGIRequestHandler

from docs.authors import authors_spec
from models import (
    BOOKS,
    AUTHORS,
    get_all_books,
    init_db,
    add_book,
    get_book_by_id,
    update_book_by_id,
    delete_book_by_id,
    Book,
    get_all_authors,
    Author,
    add_author,
    get_author_by_id,
    delete_author_by_id,
)
from schemas import (
    book_schema,
    author_schema,
    book_update_schema,
    AuthorSchema,
    BookSchema,
    BookUpdateSchema,
)


spec = APISpec(
    title="Books Api",
    version="1.0.0",
    openapi_version="2.0",
    plugins=[
        FlaskPlugin(),
        MarshmallowPlugin(),
    ],
)

app = Flask(__name__)
api = Api(app)


class BookList(Resource):
    @swag_from("docs/books/get_books.yml")
    def get(self) -> tuple[list[dict], int]:
        return book_schema.dump(get_all_books(), many=True), 200

    @swag_from("docs/books/create_book.yml")
    def post(self) -> tuple[dict, int]:
        data = request.json
        try:
            author = data.get("author", None)
            if isinstance(author, int):
                validated_data = book_update_schema.load(data)
            else:
                validated_data = book_schema.load(data)
                author_schema.load(author)
        except ValidationError as exc:
            return exc.messages, 400

        author_data = validated_data["author"]
        author_id = None

        if isinstance(author_data, int):
            author_id = author_data
        elif isinstance(author_data, dict):
            author = Author(**author_data)
            new_author = add_author(author)
            author_id = new_author.id

        validated_data["author"] = author_id

        book = Book(**validated_data)
        new_book = add_book(book)

        return book_update_schema.dump(new_book), 201


class BookDetail(Resource):
    @swag_from("docs/books/get_book.yml")
    def get(self, id: int) -> tuple[dict, int]:
        book = get_book_by_id(id)

        if not book:
            return {"message": "Book not found"}, 404

        return book_schema.dump(book), 200

    @swag_from("docs/books/update_book.yml")
    def put(self, id: int) -> tuple[dict, int]:
        book = get_book_by_id(id)

        if not book:
            return {"message": "Book not found"}, 404

        data = request.json
        try:
            validated_data = book_update_schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400

        book.title = validated_data["title"]
        book.author = validated_data["author"]

        update_book_by_id(id, book)
        return book_update_schema.dump(book), 200

    @swag_from("docs/books/delete_book.yml")
    def delete(self, id: int) -> tuple[dict, int]:
        book = get_book_by_id(id)

        if not book:
            return {"message": "Book not found"}, 404

        delete_book_by_id(id)

        return {"message": "Book has been deleted"}, 204


class AuthorList(Resource):
    @swag_from(authors_spec["paths"]["/api/authors"]["get"])
    def get(self) -> tuple[list[dict], int]:
        return author_schema.dump(get_all_authors(), many=True), 200

    @swag_from(authors_spec["paths"]["/api/authors"]["post"])
    def post(self) -> tuple[dict, int]:
        data = request.json
        try:
            validated_data = author_schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400

        author = Author(**validated_data)
        new_author = add_author(author)

        return author_schema.dump(new_author), 201


class AuthorDetail(Resource):
    @swag_from(authors_spec["paths"]["/api/authors/{id}"]["get"])
    def get(self, id: int) -> tuple[dict, int]:
        author = get_author_by_id(id)

        if not author:
            return {"message": "Author not found"}, 404

        return author_schema.dump(author), 200

    @swag_from(authors_spec["paths"]["/api/authors/{id}"]["delete"])
    def delete(self, id: int) -> tuple[dict, int]:
        author = get_author_by_id(id)

        if not author:
            return {"message": "Author not found"}, 404

        delete_author_by_id(id)

        return {"message": "Author has been deleted"}, 204


api.add_resource(BookList, "/api/books")
api.add_resource(BookDetail, "/api/books/<int:id>")
api.add_resource(AuthorList, "/api/authors")
api.add_resource(AuthorDetail, "/api/authors/<int:id>")

template = spec.to_flasgger(
    app,
    definitions=[AuthorSchema, BookSchema, BookUpdateSchema],
)

swagger = Swagger(app, template=template)

if __name__ == "__main__":
    init_db(initial_records=[BOOKS, AUTHORS])
    WSGIRequestHandler.protocol_version = "HTTP/1.1"
    app.run(debug=True, port=8000)
