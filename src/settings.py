import enum

from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class DBType(enum.StrEnum):
    SQLITE = enum.auto()
    POSTGRESQL = enum.auto()


class DBSettings(BaseModel):
    db_type: DBType = DBType.POSTGRESQL
    database: str  # For SQLite, this is the filename
    host: str = ""
    port: int = 0
    username: str = ""
    password: str = ""

    @property
    def is_sqlite(self) -> bool:
        """Check if the database type is SQLite."""
        return self.db_type == DBType.SQLITE

    @property
    def is_postgresql(self) -> bool:
        """Check if the database type is PostgreSQL."""
        return self.db_type == DBType.POSTGRESQL

    def is_valid(self) -> bool:
        """Check if the database settings are valid based on the db_type."""
        if self.is_sqlite:
            return bool(self.database)
        if self.is_postgresql:
            return all(
                [self.host, self.port, self.database, self.username, self.password]
            )
        return False


class Settings(BaseSettings):
    db: DBSettings
    seed_db: bool = False

    model_config = SettingsConfigDict(
        env_file=(".env.dev", ".env"),
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
    )


settings = Settings()
