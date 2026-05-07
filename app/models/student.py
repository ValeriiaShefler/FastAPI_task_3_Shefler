from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from models.group import Group

class Student(SQLModel, table=True):
    #модель студента для базы данных
    __tablename__ = "students"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    first_name: str = Field(max_length=30)
    last_name: str = Field(max_length=30)
    middle_name: Optional[str] = Field(default=None, max_length=30)
    email: str = Field(unique=True, max_length=50)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    group_id: Optional[int] = Field(default=None, foreign_key="groups.id")
    #дополнительно добавим связь с группой для удобства
    group: Optional["Group"] = Relationship(back_populates="students")