import factory
import factory.fuzzy as fuzzy
import random

from faker import Faker
from main.models import Client, Parking
from main.app import db


class ClientFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Client
        sqlalchemy_session = db.session

    name = factory.Faker("first_name")
    surname = factory.Faker("last_name")

    @factory.lazy_attribute
    def credit_card(self):
        if random.choice([True, False]):
            return f"{random.randint(1000, 9999)} {random.randint(1000, 9999)} {random.randint(1000, 9999)} {random.randint(1000, 9999)}"
        return None

    @factory.lazy_attribute
    def car_number(self):
        fake = Faker()
        number = f"{random.randint(1000, 9999)} {''.join(fake.random_letters(length=2)).upper()}-{random.randint(1, 9)}"
        return number


class ClientWithCreditCardFactory(ClientFactory):
    credit_card = f"{random.randint(1000, 9999)} {random.randint(1000, 9999)} {random.randint(1000, 9999)} {random.randint(1000, 9999)}"


class ClientWithoutCreditCardFactory(ClientFactory):
    credit_card = None


class ParkingFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Parking
        sqlalchemy_session = db.session

    address = factory.Faker("address")
    opened = fuzzy.FuzzyChoice([True, False])
    count_places = fuzzy.FuzzyInteger(1, 100)

    @factory.lazy_attribute
    def count_available_places(self):
        if self.opened:
            return random.randint(0, self.count_places)
        return 0


class OpenedParkingFactory(ParkingFactory):
    opened = True


class ClosedParkingFactory(ParkingFactory):
    opened = False


class NoAvailabilitiesParkingFactory(OpenedParkingFactory):
    count_available_places = 0
