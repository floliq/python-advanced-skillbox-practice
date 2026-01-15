def test_get_clients(client):
    response = client.get("/clients")
    assert response.status_code == 200
    assert response.json == [
        {
            "id": 1,
            "name": "Petr",
            "surname": "Petrov",
            "credit_card": "0000 0000 0000 0000",
            "car_number": "2353 YX-8",
        }
    ]


def test_get_client(client):
    response = client.get("/clients/1")
    assert response.status_code == 200
    assert response.json == {
        "id": 1,
        "name": "Petr",
        "surname": "Petrov",
        "credit_card": "0000 0000 0000 0000",
        "car_number": "2353 YX-8",
    }


def test_get_unexist_client(client):
    response = client.get("/clients/1000")
    assert response.status_code == 404
    assert response.json == {"error": "Client not found"}


def test_create_client(client):
    response = client.post(
        "/clients",
        json={
            "name": "Test",
            "surname": "Testov",
            "credit_card": "1111 1111 1111 1111",
            "car_number": "7777 XX-7",
        },
    )

    assert response.status_code == 201


def test_create_client_missing_fields(client):
    test_cases = [
        {
            "json": {
                "surname": "Testov",
                "credit_card": "1111 1111 1111 1111",
                "car_number": "7777 XX-7",
            },
            "missing_field": "name",
        },
        {
            "json": {
                "name": "Test",
                "credit_card": "1111 1111 1111 1111",
                "car_number": "7777 XX-7",
            },
            "missing_field": "surname",
        },
    ]

    for test_case in test_cases:
        response = client.post("/clients", json=test_case["json"])
        assert response.status_code == 400
        assert "Validation error" in response.json["error"]
        errors = response.json["details"]
        assert any(test_case["missing_field"] in str(error) for error in errors)
