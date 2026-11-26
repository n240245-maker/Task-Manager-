from app.database.base import Base
from sqlalchemy import (
                String,
                Integer,
                DateTime,
                func,
                ForeignKey,
                Text,
                Boolean,
            )
from datetime import datetime
from sqlalchemy.orm import Mapped , mapped_column,relationship



class Task(Base):
    __tablename__ = "tasks"
    id : Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )
    
    title : Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    description : Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )
    
    completed : Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )
    
    user_id : Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )
    
    created_at : Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    owner:Mapped["User"] = relationship(
            back_populates="tasks"
        )
    
    
    
    
    