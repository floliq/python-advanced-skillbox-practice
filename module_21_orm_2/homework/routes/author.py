from flask import Blueprint, jsonify

from models import session, Author

author_route = Blueprint("author", __name__)


@author_route.route("/authors/<int:author_id>/books/count", methods=["GET"])
def get_author_count_of_books(author_id):
    try:
        author = session.query(Author).filter(Author.id == author_id).first()
        if not author:
            return jsonify({"error": "Автор не найден"}), 404

        response_data = {
            "author_id": author.id,
            "author_name": f"{author.name} {author.surname}",
            "total_available_books": author.total_available_books,
        }

        return jsonify(response_data), 200
    except Exception as e:
        return jsonify({"error": f"Произошла ошибка: {str(e)}"}), 500
