from sqlalchemy import BigInteger
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)

    __table_args__ = ({"schema": "core"},)

    # z nazw klas mozna robic nazwy tabel
