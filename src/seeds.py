from datetime import datetime

from sqlmodel import Session

from src.models import RelationshipEntry, User


def seed_db(session: Session) -> None:
    """Seed the database with initial data."""

    # Users
    user = User(name="John Doe", email="john.doe@example.com")

    # Relationship Entries
    entry_1 = RelationshipEntry(
        user=user,
        date_start=datetime(2024, 1, 1),
        date_end=datetime(2024, 12, 31),
        role="Engineer",
        company_name="Tech Corp",
    )
    entry_2 = RelationshipEntry(
        user=user,
        date_start=datetime(2025, 1, 1),
        role="Manager",
        company_name="Business Inc",
    )

    # Commit to the database
    session.add_all([user, entry_1, entry_2])
    session.commit()
