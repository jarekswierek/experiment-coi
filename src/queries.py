from datetime import datetime

from sqlmodel import Sequence, Session, select

from src.models import RelationshipEntry, User


def get_user(session: Session, email: str) -> User | None:
    """Retrieve a user by their email."""
    statement = select(User).where(User.email == email)
    result = session.exec(statement).first()
    return result


def get_relationships(
    session: Session,
    user: User,
    start_date: datetime,
    end_date: datetime | None = None,
) -> Sequence[RelationshipEntry]:
    """Retrieve relationships for a user within a specified date range."""
    statement = (
        select(RelationshipEntry)
        .where(RelationshipEntry.user_id == user.id)
        .where(
            (RelationshipEntry.date_end.is_(None))
            | (RelationshipEntry.date_end >= start_date)
        )
    )

    if end_date is not None:
        statement = statement.where(RelationshipEntry.date_start <= end_date)

    results = session.exec(statement)

    return results.all()
