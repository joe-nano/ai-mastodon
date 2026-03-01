from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from ai_mastodon.settings import settings
import os


class Base(DeclarativeBase):
    pass


def ensure_dirs():
    url = settings.DATABASE_URL
    if url.startswith("sqlite"):
        os.makedirs("data", exist_ok=True)


engine = create_engine(settings.DATABASE_URL, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
