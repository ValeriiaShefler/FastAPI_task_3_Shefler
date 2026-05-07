from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class StudentBase(BaseModel):
    #схема самого студента
    first_name: str = Field(min_length=1, max_length=30)
    last_name: str = Field(min_length=1, max_length=30)
    middle_name: Optional[str] = Field(None, min_length=1, max_length=30)
    email: EmailStr

class StudentCreate(StudentBase):
    #схема создания студента
    pass

class StudentUpdate(BaseModel):
    #схема обноваления данных
    first_name: Optional[str] = Field(None, min_length=1, max_length=30)
    last_name: Optional[str] = Field(None, min_length=1, max_length=30)
    middle_name: Optional[str] = Field(None, min_length=1, max_length=30)
    email: Optional[EmailStr] = None

class StudentResponse(StudentBase):
    # схема ответа на запрос
    id: int
    group_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class StudentWithGroup(StudentResponse):
    #схема с инфорцийе о группе
    group_name: Optional[str] = None