import sqlalchemy as sa

from config import get_settings

engine = sa.create_engine(str(get_settings().pg_dsn), echo=True)
