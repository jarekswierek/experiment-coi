import uuid
from datetime import datetime

from sqlmodel import Field, Relationship, SQLModel


class User(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str
    email: str = Field(index=True, unique=True)
    relationships: list["RelationshipEntry"] = Relationship(back_populates="user")


class RelationshipEntry(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    role: str
    company_name: str
    date_start: datetime
    date_end: datetime | None = None

    user_id: uuid.UUID = Field(foreign_key="user.id")
    user: User = Relationship(back_populates="relationships")
