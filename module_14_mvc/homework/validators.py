from flask_wtf import FlaskForm
from wtforms.fields.simple import StringField
from wtforms.validators import InputRequired


class NewBookValidation(FlaskForm):
    book_title = StringField(
        validators=[InputRequired("Field Book Title can't be empty")]
    )
    author_name = StringField(
        validators=[InputRequired("Field Author full name can't be empty")]
    )


class SearchFormValidation(FlaskForm):
    author_name = StringField(
        validators=[InputRequired("Field Author full name can't be empty")]
    )
