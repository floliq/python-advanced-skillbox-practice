from typing import Optional, List, Dict

from pydantic import BaseModel


class RecipeBase(BaseModel):
    id: int
    title: str
    watch_count: int
    cook_time: int

    class Config:
        from_attributes = True

class RecipeDetail(BaseModel):
    id: int
    cook_time: int
    ingredients: Dict[str, str]
    description: Optional[str] = None

class RecipeFull(RecipeBase):
    ingredients: Dict[str, str]
    description: Optional[str] = None


class RecipeCreate(BaseModel):
    title: str
    description: Optional[str] = None
    cook_time: int
    ingredients: Dict[str, str]
