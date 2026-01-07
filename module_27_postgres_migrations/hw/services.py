import random

import requests

from models import Coffee, session, User

USER_DATA_URL = "https://dummyjson.com/users?limit=10"
COFFEE_DATA_URL = "https://dummyjson.com/products/search?q=coffee"


def get_data():
    req_session = requests.Session()
    coffee_response = req_session.get(COFFEE_DATA_URL).json()

    for product in coffee_response.get("products", []):
        reviews_data = [
            review.get("comment")
            for review in product.get("reviews", [])
            if review.get("comment")
        ]

        new_coffee = Coffee(
            title=product.get("title"),
            category=product.get("category"),
            description=product.get("description"),
            reviews=reviews_data,
        )

        session.add(new_coffee)

    session.flush()

    coffee_ids = [c.id for c in session.query(Coffee.id).all()]

    users_response = req_session.get(USER_DATA_URL).json()

    for user in users_response.get("users", []):
        new_user = User(
            name=f"{user.get('lastName')} {user.get('firstName')}",
            has_sale=random.choice([True, False]),
            address=user.get("address", {}),
            coffee_id=random.choice(coffee_ids) if coffee_ids else None,
        )

        session.add(new_user)

    session.commit()
