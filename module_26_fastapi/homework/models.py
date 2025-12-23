import json

from sqlalchemy import Column, Integer, String, Text, JSON

from db import Base


class Recipe(Base):
    __tablename__ = "receipts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False, index=True)
    watch_count = Column(Integer, default=0, index=True)
    cook_time = Column(Integer, nullable=False, index=True)
    description = Column(Text)

    ingredients_json = Column(Text, default="[]")

    @property
    def ingredients(self):
        return json.loads(self.ingredients_json)

    @ingredients.setter
    def ingredients(self, value):
        self.ingredients_json = json.dumps(value)
