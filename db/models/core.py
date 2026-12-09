from sqlalchemy import Text
from sqlalchemy.orm import Mapped, mapped_column

from db.base import Base


class User(Base):
    __tablename__ = "users"

    name: Mapped[str]
    username: Mapped[str] = mapped_column(Text, unique=True)
    email: Mapped[str]
    phone: Mapped[str]
    website: Mapped[str]


class Company(Base):
    __tablename__ = "companies"

    name: Mapped[str]
    catch_phrase: Mapped[str]
    bs: Mapped[str]


class Address(Base):
    __tablename__ = "addresses"

    street: Mapped[str]
    suite: Mapped[str]
    city: Mapped[str]
    zipcode: Mapped[str]
    lat: Mapped[float]
    lng: Mapped[float]
