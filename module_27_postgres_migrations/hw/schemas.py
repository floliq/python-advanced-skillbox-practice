from pydantic import BaseModel


class Coordinates(BaseModel):
    lat: float
    lng: float


class Address(BaseModel):
    address: str
    city: str
    coordinates: Coordinates
    country: str
    postalCode: str
    state: str
    stateCode: str


class CreateUserRequest(BaseModel):
    name: str
    has_sale: bool
    address: Address
    coffee_id: int
