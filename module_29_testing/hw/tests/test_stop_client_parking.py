import pytest

from tests.factories import (
    ClientFactory,
    ClientWithCreditCardFactory,
    ClientWithoutCreditCardFactory,
)


@pytest.mark.stop_parking
def test_stop_client_parking(client):
    response = client.delete(
        "/client_parkings",
        json={
            "client_id": 1,
            "parking_id": 1,
        },
    )

    assert response.status_code == 201
    data = response.json
    assert data["time_out"] is not None
    assert data["time_in"] is not None


@pytest.mark.stop_parking
def test_stop_client_parking_missing_fields(client):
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
        response = client.delete("/client_parkings", json=test_case["json"])
        assert response.status_code == 400
        assert "Validation error" in response.json["error"]
        errors = response.json["details"]
        assert any(test_case["missing_field"] in str(error) for error in errors)


@pytest.mark.stop_parking
@pytest.mark.parametrize(
    "client_id, parking_id, expected_status, expected_error",
    [
        (999, 1, 404, "Client not found"),
        (1, 999, 404, "Parking not found"),
    ],
)
def test_stop_client_parking_with_invalid_data(
    client, db, client_id, parking_id, expected_status, expected_error
):
    response = client.delete(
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


@pytest.mark.stop_parking
def test_stop_client_parking_without_parking(client, db):
    client_obj = ClientWithCreditCardFactory()
    db.session.commit()

    response = client.delete(
        "/client_parkings",
        json={
            "client_id": client_obj.id,
            "parking_id": 1,
        },
    )

    assert response.status_code == 400
    assert response.json == {"error": "No active parking record found"}


@pytest.mark.stop_parking
def test_stop_client_parking_without_credit_card(client, db):
    client_obj = ClientWithoutCreditCardFactory()
    db.session.commit()

    response = client.delete(
        "/client_parkings",
        json={
            "client_id": client_obj.id,
            "parking_id": 1,
        },
    )

    assert response.status_code == 400
    assert response.json == {"error": "Client didn't connect credit card"}
