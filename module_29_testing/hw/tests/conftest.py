from datetime import datetime

import pytest

from main.app import create_app, db as _db
from main.models import Client, Parking, ClientParking


@pytest.fixture
def app():
    _app = create_app()
    _app.config["TESTING"] = True
    _app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite://"

    with _app.app_context():
        _db.create_all()

        client = Client(
            name="Petr",
            surname="Petrov",
            credit_card="0000 0000 0000 0000",
            car_number="2353 YX-8",
        )

        parking = Parking(
            address="Pritickaya street 8",
            opened=True,
            count_places=12,
            count_available_places=12,
        )

        client_parking = ClientParking(
            client_id=1, parking_id=1, time_in=datetime.now()
        )

        _db.session.add(client)
        _db.session.add(parking)
        _db.session.add(client_parking)
        _db.session.commit()

        yield _app
        _db.session.close()
        _db.drop_all()


@pytest.fixture
def client(app):
    client = app.test_client()
    yield client


@pytest.fixture
def db(app):
    with app.app_context():
        yield _db


@pytest.fixture
def sample_client(db):
    client = Client(
        name="Ivan",
        surname="Ivanov",
        credit_card="0000 0000 0000 0000",
        car_number="2353 YX-8",
    )
