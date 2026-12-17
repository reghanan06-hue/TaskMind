from sqlalchemy import String, Integer # import classe String, Integer en sqlalchemy
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.connection import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        index=True
    )
    password: Mapped[str] = mapped_column(
    String(255),
    nullable=False
   )   
    
    age: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    # tasks = relationship("Task", back_populates="user")
    tasks = relationship(
    "Task",
    back_populates="user",
    cascade="all, delete-orphan"
)
    profile = relationship(
        "Profile",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan"

    )
