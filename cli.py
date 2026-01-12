from datetime import datetime
from pprint import pprint

import typer

from src.commands.get_relationships import GetRelationships
from src.commands.init_db import InitDB
from src.database import get_db_engine
from src.settings import settings

app = typer.Typer(name="Experiment CLI")


@app.command()
def init():
    """Initialize and optionally seed the database."""
    InitDB(
        db_engine=get_db_engine(settings),
        settings=settings,
    )()


@app.command()
def relationships(
    user_email: str,
    start_date: datetime,
    end_date: datetime | None = None,
) -> None:
    """Fetch and display relationships for a user within a date range."""
    db_engine = get_db_engine(settings)
    result = GetRelationships(db_engine)(
        user_email=user_email,
        start_date=start_date,
        end_date=end_date,
    )

    for relationship in result:
        pprint(relationship.dict())


if __name__ == "__main__":
    app()
