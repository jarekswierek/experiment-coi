from sqlalchemy import Engine
from sqlmodel import Session, SQLModel

from src.seeds import seed_db
from src.settings import Settings


class InitDB:
    """Initialize the database and seed it with initial data.

    Usage:
        InitDB(db_engine, settings)()
    """

    def __init__(self, db_engine: Engine, settings: Settings):
        self.db_engine = db_engine
        self.settings = settings

    def _initialize_database(self) -> None:
        SQLModel.metadata.create_all(self.db_engine)

    def _seed_database(self) -> None:
        with Session(self.db_engine) as session:
            seed_db(session)

    def __call__(self) -> None:
        self._initialize_database()

        if self.settings.seed_db:
            self._seed_database()
