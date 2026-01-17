import json
import os
import tempfile
from typing import AsyncGenerator

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from db import Base, get_db
from main import app
from models import Recipe

TEST_DB_FILE = tempfile.mktemp(suffix=".db")
SQLALCHEMY_DATABASE_URL = f"sqlite+aiosqlite:///{TEST_DB_FILE}"

engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}, echo=False
)

TestingSessionLocal = async_sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)


async def get_test_db() -> AsyncGenerator[AsyncSession, None]:
    async with TestingSessionLocal() as session:
        yield session


app.dependency_overrides[get_db] = get_test_db


@pytest.fixture(autouse=True)
async def setup_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

    # Закрываем engine
    await engine.dispose()

    if os.path.exists(TEST_DB_FILE):
        os.remove(TEST_DB_FILE)


@pytest.fixture
async def async_client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client


@pytest.fixture
async def sample_recipes():
    recipes_data = [
        {
            "id": 1,
            "title": "Паста Карбонара",
            "cook_time": 20,
            "description": "Классическая итальянская паста",
            "watch_count": 150,
            "ingredients_json": json.dumps(
                {
                    "спагетти": "200гр",
                    "бекон": "50гр",
                    "яйца": "2шт",
                    "пармезан": "100гр",
                }
            ),
        },
        {
            "id": 2,
            "title": "Салат Цезарь",
            "cook_time": 15,
            "description": "Салат с курицей и сухариками",
            "watch_count": 200,
            "ingredients_json": json.dumps(
                {
                    "курица": "100гр",
                    "салат": "100гр",
                    "сухарики": "100гр",
                    "соус цезарь": "100гр",
                }
            ),
        },
    ]

    async with TestingSessionLocal() as session:
        await session.execute(Recipe.__table__.delete())
        await session.commit()

        recipes_objects = []
        for recipe_data in recipes_data:
            recipe = Recipe(**recipe_data)
            session.add(recipe)
            recipes_objects.append(recipe)

        await session.commit()

        for recipe in recipes_objects:
            await session.refresh(recipe)
