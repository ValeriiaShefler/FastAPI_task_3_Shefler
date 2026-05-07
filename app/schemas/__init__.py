#все валидационные схемы

from schemas.student import (
    StudentCreate,
    StudentUpdate,
    StudentResponse,
    StudentWithGroup
)
from schemas.group import (
    GroupCreate,
    GroupUpdate,
    GroupResponse,
    GroupWithStudents
)
from schemas.common import MessageResponse

__all__ = [
    # студенты
    "StudentBase",
    "StudentCreate", 
    "StudentUpdate",
    "StudentResponse",
    "StudentWithGroup",
    #группы
    "GroupBase",
    "GroupCreate",
    "GroupUpdate", 
    "GroupResponse",
    "GroupWithStudents",
    # общее
    "MessageResponse"
]