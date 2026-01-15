from datetime import datetime

import pytest
from tests.factories import (
    ClientFactory,
    OpenedParkingFactory,
    ClosedParkingFactory,
    NoAvailabilitiesParkingFactory,
)


@pytest.mark.start_parking
def test_get_client_parkings(client):
    response = client.get("/client_parkings")
    assert response.status_code == 200
    data = response.json
    assert len(data) == 1

    assert data[0]["id"] == 1
    assert data[0]["client_id"] == 1
    assert data[0]["parking_id"] == 1
    assert data[0]["time_out"] is None

    time_in_str = data[0]["time_in"]
    assert isinstance(time_in_str, str)

    parsed_time = datetime.strptime(time_in_str, "%a, %d %b %Y %H:%M:%S %Z")
    assert isinstance(parsed_time, datetime)


@pytest.mark.start_parking
def test_start_client_parking(client, db):
    client_obj = ClientFactory()
    parking_obj = OpenedParkingFactory()
    db.session.commit()

    response = client.post(
        "/client_parkings",
        json={
            "client_id": client_obj.id,
            "parking_id": parking_obj.id,
        },
    )

    assert response.status_code == 201
    data = response.json
    assert data["time_out"] is None
    assert data["time_in"] is not None


@pytest.mark.start_parking
def test_start_client_parking_missing_fields(client):
    test_cases = [
        {
            "json": {
                "parking_id": 1,
            },
            "missing_field": "client_id",
        },
        {
            "json": {
                "parking_id": 1,
            },
            "missing_field": "parking_id",
        },
    ]

    for test_case in test_cases:
        response = client.post("/client_parkings", json=test_case["json"])
        assert response.status_code == 400
        assert "Validation error" in response.json["error"]
        errors = response.json["details"]
        assert any(test_case["missing_field"] in str(error) for error in errors)


@pytest.mark.start_parking
@pytest.mark.parametrize(
    "client_id, parking_id, expected_status, expected_error",
    [
        (999, 1, 404, "Client not found"),
        (1, 999, 404, "Parking not found"),
    ],
)
def test_start_client_parking_with_invalid_data(
    client, db, client_id, parking_id, expected_status, expected_error
):
    response = client.post(
        "/client_parkings",
        json={
            "client_id": client_id,
            "parking_id": parking_id,
        },
    )

    assert response.status_code == expected_status
    data = response.json
    assert "error" in data
    assert expected_error in data["error"]


@pytest.mark.start_parking
def test_start_client_parking_with_closed_parking(client, db):
    client_obj = ClientFactory()
    parking_obj = ClosedParkingFactory()
    db.session.commit()

    response = client.post(
        "/client_parkings",
        json={
            "client_id": client_obj.id,
            "parking_id": parking_obj.id,
        },
    )

    assert response.status_code == 400
    assert response.json == {"error": "Parking is closed"}


@pytest.mark.start_parking
def test_start_client_parking_with_no_places_parking(client, db):
    client_obj = ClientFactory()
    parking_obj = NoAvailabilitiesParkingFactory()
    db.session.commit()

    response = client.post(
        "/client_parkings",
        json={
            "client_id": client_obj.id,
            "parking_id": parking_obj.id,
        },
    )

    assert response.status_code == 400
    assert response.json == {"error": "No available parking spaces"}


@pytest.mark.start_parking
def test_start_client_parking_with_no_client_already_parking(client):
    response = client.post(
        "/client_parkings",
        json={
            "client_id": 1,
            "parking_id": 1,
        },
    )

    assert response.status_code == 400
    assert response.json == {"error": "Client is already on this parking"}
