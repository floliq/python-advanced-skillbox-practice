from flask import Flask, jsonify, request
from pydantic import ValidationError
from sqlalchemy import inspect, func

from models import Base, engine, session, Coffee, User
from schemas import CreateUserRequest
from services import get_data

app = Flask(__name__)


@app.before_request
def before_request_func():
    coffee_count = session.query(func.count(Coffee.id)).scalar()

    if coffee_count == 0:
        get_data()


@app.route("/coffee", methods=["GET"])
def get_all_coffee():
    try:
        title = request.args.get("title")

        if title:
            results = (
                session.query(Coffee)
                .filter(
                    Coffee.title.match(title.strip(), postgresql_regconfig="english")
                )
                .all()
            )
        else:
            results = session.query(Coffee).all()

        coffee_list = [coffee.to_json() for coffee in results]
        return jsonify(coffee_list), 200
    except Exception as e:
        return jsonify({"detail": str(e)}), 500


@app.route("/coffee/unique", methods=["GET"])
def get_unique_reviews():
    try:
        all_coffee = session.query(Coffee).all()

        all_reviews = [
            review
            for coffee in all_coffee
            if coffee.reviews
            for review in coffee.reviews
        ]

        unique_reviews = sorted(set(all_reviews))

        return jsonify({"result": unique_reviews}), 200
    except Exception as e:
        return jsonify({"detail": str(e)}), 500


@app.route("/users", methods=["GET"])
def get_all_users():
    try:
        country = request.args.get("country")
        if country:
            all_users = (
                session.query(User)
                .filter(User.address["country"].as_string().ilike(f"%{country}%"))
                .all()
            )
        else:
            all_users = session.query(User).all()
        users_list = [user.to_json() for user in all_users]
        return jsonify(users_list), 200
    except Exception as e:
        return jsonify({"detail": str(e)}), 500


@app.route("/users", methods=["POST"])
def add_new_user():
    try:
        validated_data = CreateUserRequest(**request.json)

        new_user = User(
            name=validated_data.name,
            has_sale=validated_data.has_sale,
            address=validated_data.address.model_dump(),
            coffee_id=validated_data.coffee_id,
        )

        session.add(new_user)
        session.commit()

        return jsonify(new_user.to_json()), 201

    except ValidationError as e:
        return jsonify({"error": "Validation error", "details": e.errors()}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
