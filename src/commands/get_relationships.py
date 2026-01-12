from datetime import datetime

import typer
from sqlalchemy import Engine
from sqlmodel import Sequence, Session

from src.models import RelationshipEntry
from src.queries import get_relationships, get_user


class GetRelationships:
    """Fetch relationships for a user within a specified date range.

    Usage:
        GetRelationships(db_engine)(
            user_email="john.doe@example.com",
            start_date=datetime(2023, 1, 1),
            end_date=datetime(2023, 12, 31),
        )
    """

    def __init__(self, db_engine: Engine):
        self.db_engine = db_engine

    def __call__(
        self,
        user_email: str,
        start_date: datetime,
        end_date: datetime | None = None,
    ) -> Sequence[RelationshipEntry]:
        with Session(self.db_engine) as session:
            user = get_user(session, user_email)
            if not user:
                print(f"User with email {user_email} not found.")
                raise typer.Exit(code=1)

            return get_relationships(session, user, start_date, end_date)
