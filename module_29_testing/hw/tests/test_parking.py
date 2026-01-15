def test_get_parkings(client):
    response = client.get("/parkings")
    assert response.status_code == 200
    assert response.json == [
        {
            "id": 1,
            "address": "Pritickaya street 8",
            "opened": True,
            "count_places": 12,
            "count_available_places": 12,
        }
    ]


def test_create_parking(client):
    response = client.post(
        "/parkings",
        json={
            "address": "Test Address",
            "opened": True,
            "count_places": 30,
            "count_available_places": 30,
        },
    )

    assert response.status_code == 201


def test_create_parking_missing_fields(client):
    test_cases = [
        {
            "json": {
                "opened": True,
                "count_places": 30,
                "count_available_places": 30,
            },
            "missing_field": "address",
        },
        {
            "json": {
                "address": "Test Address",
                "count_places": 30,
                "count_available_places": 30,
            },
            "missing_field": "opened",
        },
        {
            "json": {
                "address": "Test Address",
                "opened": True,
                "count_available_places": 30,
            },
            "missing_field": "count_places",
        },
        {
            "json": {
                "address": "Test Address",
                "opened": True,
                "count_places": 30,
            },
            "missing_field": "count_available_places",
        },
    ]

    for test_case in test_cases:
        response = client.post("/parkings", json=test_case["json"])
        assert response.status_code == 400
        assert "Validation error" in response.json["error"]
        errors = response.json["details"]
        assert any(test_case["missing_field"] in str(error) for error in errors)


def test_create_parking_with_wrong_count_available_places(client):
    parking_data = {
        "address": "Test address",
        "opened": True,
        "count_places": 30,
        "count_available_places": 32,
    }

    response = client.post("/parkings", json=parking_data)
    assert response.status_code == 400
    assert response.json == {
        "error": "Validation failed",
        "details": f"Available parking spaces ({parking_data['count_available_places']}) "
        f"cannot exceed total spaces ({parking_data['count_places']})",
    }
