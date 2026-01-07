import os
from typing import List

from dotenv import load_dotenv
from sqlalchemy import create_engine, Boolean, JSON, ForeignKey
from sqlalchemy.orm import sessionmaker, relationship, Mapped, declarative_base
from sqlalchemy import Column, String, ARRAY, Integer, Sequence

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, echo=True)
Session = sessionmaker(bind=engine)
session = Session()

Base = declarative_base()


class Coffee(Base):
    __tablename__ = "coffee"

    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    category = Column(String(200))
    description = Column(String(200))
    reviews = Column(ARRAY(String))
    user: Mapped[List["User"]] = relationship(back_populates="coffee")

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    has_sale = Column(Boolean)
    surname = Column(String(50))
    patronomic = Column(String(50))
    address = Column(JSON)
    coffee_id = Column(ForeignKey("coffee.id"))

    coffee: Mapped["Coffee"] = relationship(back_populates="user")

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
