"""Database configuration and SQLAlchemy session management."""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from src.config import get_settings


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy ORM models."""

    pass


settings = get_settings()

engine = create_engine(settings.database_url)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
)


def get_db() -> Generator[Session, None, None]:
    """
    Provide a database session for FastAPI endpoints.

    Yields:
        Active SQLAlchemy session.

    The session is closed automatically after request processing.
    """
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()