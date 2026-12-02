from sqlalchemy import BigInteger, Text
from sqlalchemy.orm import Mapped, mapped_column

from db.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str]
    username: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    email: Mapped[str]
    phone: Mapped[str]
    website: Mapped[str]

    __table_args__ = ({"schema": "core"},)


class Company(Base):
    __tablename__ = "companies"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str]
    catch_phrase: Mapped[str]
    bs: Mapped[str]

    __table_args__ = ({"schema": "core"},)


class Address(Base):
    __tablename__ = "addresses"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    street: Mapped[str]
    suite: Mapped[str]
    city: Mapped[str]
    zipcode: Mapped[str]
    lat: Mapped[float]
    lng: Mapped[float]

    __table_args__ = ({"schema": "core"},)
