from marshmallow import validates, ValidationError
from flasgger import Schema, fields

from models import get_book_by_title, get_author_by_id


class AuthorSchema(Schema):
    id = fields.Int(dump_only=True)
    first_name = fields.Str(required=True)
    last_name = fields.Str(required=True)
    middle_name = fields.Str(required=False)


class BookSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True)
    author = fields.Nested(AuthorSchema, required=True)

    @validates("title")
    def validate_title(self, title: str, **kwargs) -> None:
        if get_book_by_title(title) is not None:
            raise ValidationError(
                'Book with title "{title}" already exists, '
                "please use a different title.".format(title=title)
            )

    @validates("author")
    def validate_author(self, author, **kwargs) -> None:
        if isinstance(author, int):
            if get_author_by_id(author) is None:
                raise ValidationError(f"Author with id {author} does not exist")
        elif isinstance(author, dict):
            try:
                author_schema.load(author)
            except ValidationError as exc:
                raise ValidationError(exc.messages)
        else:
            raise ValidationError(
                "Author must be either an ID (integer) or an author object"
            )


class BookUpdateSchema(BookSchema):
    author = fields.Int(required=True)


book_schema = BookSchema()
book_update_schema = BookUpdateSchema()
author_schema = AuthorSchema()
