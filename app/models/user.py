from app.database.base import Base
from sqlalchemy import String,Integer,DateTime,func
from datetime import datetime
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped , mapped_column

class User(Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )
    
    username : Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )
    
    email : Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )
    
    password_hash : Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    created_at : Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    
    #Relationship between user and tasks--------
    tasks:Mapped[list["Task"]] = relationship(
        back_populates="owner"
    )
    
    
    
