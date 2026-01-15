from typing import Optional

from pydantic import BaseModel, Field


class CreateClientRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    surname: str = Field(..., min_length=1, max_length=50)
    credit_card: Optional[str] = Field(None, max_length=50)
    car_number: Optional[str] = Field(None, max_length=10)


class CreateParkingRequest(BaseModel):
    address: str = Field(..., min_length=1, max_length=100)
    count_places: int = Field(..., gt=0)
    opened: bool
    count_available_places: int = Field(..., ge=0)


class ParkingCarRequest(BaseModel):
    client_id: int
    parking_id: int
