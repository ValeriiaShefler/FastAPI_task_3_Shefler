from fastapi import HTTPException, status

class StudentNotFoundError(HTTPException):
    #Ошибка: студент не найден
    def __init__(self, student_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Студент с id {student_id} не найден"
        )

class GroupNotFoundError(HTTPException):
    #Ошибка: группа не найдена
    def __init__(self, group_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Группа с id {group_id} не найдена"
        )

class StudentAlreadyInGroupError(HTTPException):
    #Ошибка: студент уже состоит в группе
    def __init__(self, student_id: int, group_id: int):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Студент уже состоит в группе, вы можете перевести его в другую"
        )

class StudentNotInGroupError(HTTPException):
    #Ошибка: студент не состоит в группе
    def __init__(self, student_id: int, group_id: int = 0, is_transfer: bool = False):
        if is_transfer:
            detail = "Студент пока не состоит ни в одной группе, сначала добавьте его в группу"
        else:
            detail = "Данный студент не состоит в группе"
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=detail
        )

class EmailAlreadyExistsError(HTTPException):
    #Ошибка: email уже используется другим студентом
    def __init__(self, email: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Студент с email {email} уже существует"
        )

class GroupNameAlreadyExistsError(HTTPException):
    #Ошибка: название группы уже существует
    def __init__(self, name: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Группа с названием {name} уже существует"
        )