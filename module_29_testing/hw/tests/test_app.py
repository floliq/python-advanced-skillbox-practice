import pytest


@pytest.mark.parametrize("route", ["/clients", "/parkings", "/client_parkings"])
def test_route_status(client, route):
    rv = client.get(route)
    assert rv.status_code == 200


def test_stop_parking_car(client):
    response = client.delete(
        "/client_parkings",
        json={
            "client_id": 1,
            "parking_id": 1,
        },
    )

    assert response.status_code == 201
