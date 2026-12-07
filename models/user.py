from config.db import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    usrename: Mapped[str] = mapped_column(String(50), nullable=False)
    password: Mapped[str] = mapped_column(String, nullable=False)
