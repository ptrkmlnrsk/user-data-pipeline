import sqlalchemy as sa

from config import DATABASE_URL

engine = sa.create_engine(DATABASE_URL, echo=True)
