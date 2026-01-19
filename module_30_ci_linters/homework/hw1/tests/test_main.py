import pytest


@pytest.mark.anyio
async def test_get_recipes(async_client, sample_recipes):
    response = await async_client.get("/recipes/")

    assert response.status_code == 200
    assert response.json() == [
        {
            "cook_time": 15,
            "id": 2,
            "title": "Салат Цезарь",
            "watch_count": 200,
        },
        {
            "cook_time": 20,
            "id": 1,
            "title": "Паста Карбонара",
            "watch_count": 150,
        },
    ]


@pytest.mark.anyio
async def test_get_recipe(async_client, sample_recipes):
    response = await async_client.get("/recipes/1/")

    assert response.status_code == 200
    assert response.json() == {
        "cook_time": 20,
        "description": "Классическая итальянская паста",
        "id": 1,
        "ingredients": {
            "бекон": "50гр",
            "пармезан": "100гр",
            "спагетти": "200гр",
            "яйца": "2шт",
        },
    }


@pytest.mark.anyio
async def test_create_recipe(async_client, sample_recipes):
    response = await async_client.post(
        "/recipes/",
        json={
            "title": "Греческий салат",
            "cook_time": 10,
            "description": "Освежающий овощной салат с сыром фета",
            "ingredients": {
                "помидоры": "2 шт",
                "огурцы": "1 шт",
                "перец болгарский": "1 шт",
                "красный лук": "0.5 шт",
                "сыр фета": "150 гр",
                "маслины": "50 гр",
                "оливковое масло": "2 ст.л.",
                "орегано": "по вкусу",
            },
        },
    )

    assert response.status_code == 201
    assert response.json() == {
        "id": 3,
        "watch_count": 0,
        "title": "Греческий салат",
        "cook_time": 10,
        "description": "Освежающий овощной салат с сыром фета",
        "ingredients": {
            "помидоры": "2 шт",
            "огурцы": "1 шт",
            "перец болгарский": "1 шт",
            "красный лук": "0.5 шт",
            "сыр фета": "150 гр",
            "маслины": "50 гр",
            "оливковое масло": "2 ст.л.",
            "орегано": "по вкусу",
        },
    }
