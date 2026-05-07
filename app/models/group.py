from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List, TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from models.student import Student

class Group(SQLModel, table=True):
    #модель группы для базы данных
    __tablename__ = "groups"
   
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(unique=True, max_length=50)
    #описание группы 
    description: Optional[str] = Field(default=None, max_length=400)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    #установление связи со студентами типа один ко многим
    students: List["Student"] = Relationship(back_populates="group")