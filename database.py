from sqlmodel import SQLModel, Field, create_engine
from datetime import datetime, timezone
from typing import Optional
from datetime import date


def utc_now():
    return datetime.now(timezone.utc)


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    password_hash: str
    created_at: datetime = Field(default_factory=utc_now)
    daily_calls: int = 0
    last_call_date: date | None = Field(default=None)


class Receipt(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    vendor: str
    date: str
    total: float
    needs_review: bool = False
    review_reason: Optional[str] = None
    created_at: datetime = Field(default_factory=utc_now)


class ScanLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    status: str
    error_message: Optional[str] = None
    duration_seconds: float
    created_at: datetime = Field(default_factory=utc_now)


engine = create_engine("sqlite:///receipts.db")


def init_db():
    SQLModel.metadata.create_all(engine)