from contextlib import asynccontextmanager
from typing import List

from fastapi import Depends, FastAPI, HTTPException, Path
from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from db import Base, engine, get_db, session
from models import Recipe
from schemas import RecipeBase, RecipeCreate, RecipeDetail, RecipeFull


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await session.close()
    await engine.dispose()


app = FastAPI(
    lifespan=lifespan,
    title="Recipe API",
    description="API для управления кулинарными рецептами",
    version="1.0.0",
)

recipe_tags = [
    {
        "name": "recipes",
        "description": "Операции с рецептами (чтение, создание, "
        "обновление, удаление)",
    }
]


@app.get(
    "/recipes/",
    response_model=List[RecipeBase],
    tags=["recipes"],
    summary="Получить список рецептов",
    description="""
    Возвращает список всех рецептов, отсортированных по
    популярности (количеству просмотров).

    **Важно:** Рецепты сортируются по убыванию количества просмотров.
    """,
    response_description="Список рецептов",
)
async def get_recipes(db: AsyncSession = Depends(get_db)):
    query = select(Recipe).order_by(desc(Recipe.watch_count))
    result = await db.execute(query)
    recipes = result.scalars().all()
    return recipes


@app.get(
    "/recipes/{recipe_id}/",
    response_model=RecipeDetail,
    tags=["recipes"],
    summary="Получить детальную информацию о рецепте",
    description="""
    Возвращает детальную информацию о конкретном рецепте.

    **Особенность:** При каждом запросе увеличивает счетчик
    просмотров (watch_count) на 1.
    """,
)
async def get_recipe(
    recipe_id: int = Path(..., title="ID рецепта", ge=1),
    db: AsyncSession = Depends(get_db),
):
    query = select(Recipe).where(Recipe.id == recipe_id)
    result = await db.execute(query)
    recipe = result.scalar_one_or_none()

    if recipe is None:
        raise HTTPException(
            status_code=404, detail=f"Рецепт с ID {recipe_id} не найден"
        )

    recipe.watch_count += 1  # type: ignore
    await db.commit()
    await db.refresh(recipe)

    return recipe


@app.post(
    "/recipes/",
    response_model=RecipeFull,
    tags=["recipes"],
    status_code=201,
    summary="Создать новый рецепт",
    description="""
    Создает новый рецепт в системе.

    **Требования:**
    - Все поля обязательны для заполнения
    """,
)
async def create_recipe(recipe: RecipeCreate, db: AsyncSession = Depends(get_db)):
    new_recipe = Recipe(
        title=recipe.title,
        description=recipe.description,
        cook_time=recipe.cook_time,
        ingredients=recipe.ingredients,
    )

    db.add(new_recipe)
    await db.commit()
    await db.refresh(new_recipe)
    return new_recipe
