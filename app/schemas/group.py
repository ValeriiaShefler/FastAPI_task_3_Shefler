from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from schemas.student import StudentResponse

class GroupBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)

class GroupCreate(GroupBase):
    pass

class GroupUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)

class GroupResponse(GroupBase):
    id: int
    created_at: datetime
    updated_at: datetime
    students_count: Optional[int] = 0  # Количество студентов в группе
    
    class Config:
        from_attributes = True

class GroupWithStudents(GroupResponse):
    #схема группы со списком студентов, остальное аналогично schemas/student.py
    students: List[StudentResponse] = []