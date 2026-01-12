from sqlalchemy import Engine
from sqlmodel import create_engine

from src.settings import Settings


def get_db_engine(settings: Settings) -> Engine:
    """Get the database engine based on the provided settings."""

    settings.db.is_valid(), "Invalid database settings."

    if settings.db.is_sqlite:
        engine = create_engine(f"sqlite:///{settings.db.database}")
    elif settings.db.is_postgresql:
        raise NotImplementedError("PostgreSQL support is not implemented yet.")
    else:
        raise ValueError("Unsupported database type.")

    return engine
