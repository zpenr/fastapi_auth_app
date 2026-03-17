from sqlalchemy import select
from sqlalchemy.orm import Mapped, mapped_column
from database.database import Base

class Users(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    login: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str]