from sqlmodel import Session, select
from typing import List, Optional
from models.student import Student
from models.group import Group
from schemas.student import StudentCreate, StudentUpdate
from core.exception import (
    StudentNotFoundError, 
    EmailAlreadyExistsError,
    GroupNotFoundError,
    StudentAlreadyInGroupError,
    StudentNotInGroupError
)


class StudentService:
    #сервис работы со студентами
    def __init__(self, session: Session):
        self.session = session
    
    def sozdat_studenta(self, student_data: StudentCreate) -> Student:
        #cсоздание нового стужента с проверкой того, не занят ли уже email
        sushestvuyushiy_student = self.session.exec(
            select(Student).where(Student.email == student_data.email)
        ).first()
        
        if sushestvuyushiy_student:
            raise EmailAlreadyExistsError(student_data.email)
        
        #создаем запись студента
        student = Student(**student_data.model_dump())
        self.session.add(student)
        self.session.commit()
        self.session.refresh(student)
        return student
    
    def poluchit_studenta(self, student_id: int) -> Student:
        #получение информации о студенте по id
        student = self.session.get(Student, student_id)
        if not student:
            raise StudentNotFoundError(student_id)
        return student
    
    def poluchit_vseh_studentov(self, skip: int = 0, limit: int = 100) -> List[Student]:
        #получаем список студентов с пограничной группировкой
        studenty = self.session.exec(
            select(Student).offset(skip).limit(limit)
        ).all()
        return studenty
    
    def obnovit_studenta(self, student_id: int, student_data: StudentUpdate) -> Student:
        #обновление данных
        student = self.poluchit_studenta(student_id)
        
        # если сменяется почта надо снова проверить уникальность
        if student_data.email and student_data.email != student.email:
            sushestvuyushiy = self.session.exec(
                select(Student).where(Student.email == student_data.email)
            ).first()
            if sushestvuyushiy:
                raise EmailAlreadyExistsError(student_data.email)
        
        #обновление полей
        update_data = student_data.model_dump(exclude_unset=True)
        for pole, znachenie in update_data.items():
            setattr(student, pole, znachenie)
        
        self.session.add(student)
        self.session.commit()
        self.session.refresh(student)
        return student
    
    def udalit_studenta(self, student_id: int) -> None:
        #удаление студента
        student = self.poluchit_studenta(student_id)
        self.session.delete(student)
        self.session.commit()
    
    def dobavit_studenta_v_gruppu(self, student_id: int, group_id: int) -> Student:
        #добавление студента в группу
        student = self.poluchit_studenta(student_id)
        
        # Проверяем, существует ли группа
        group = self.session.get(Group, group_id)
        if not group:
            raise GroupNotFoundError(group_id)
        
        if student.group_id is not None:
            current_group = self.session.get(Group, student.group_id)
            raise StudentAlreadyInGroupError(student_id, student.group_id)
        
        student.group_id = group_id
        self.session.add(student)
        self.session.commit()
        self.session.refresh(student)
        return student
    
    def udalit_studenta_iz_gruppy(self, student_id: int) -> Student:
        #удаление студента из гурппы
        student = self.poluchit_studenta(student_id)
        
        if not student.group_id:
            raise StudentNotInGroupError(student_id, 0)
        
        student.group_id = None
        self.session.add(student)
        self.session.commit()
        self.session.refresh(student)
        return student
    
    def perevesti_studenta(self, student_id: int, to_group_id: int) -> Student:
        #превод студента из группы в группу
        student = self.poluchit_studenta(student_id)

        if not student.group_id:
            raise StudentNotInGroupError(student_id, 0, is_transfer=True)

        #проверяем, не пытаемся ли перевести в ту же группу
        if student.group_id == to_group_id:
            raise StudentAlreadyInGroupError(student_id, to_group_id)

        # проверяем существование целевой группы
        to_group = self.session.get(Group, to_group_id)
        if not to_group:
            raise GroupNotFoundError(to_group_id)

        from_group_id = student.group_id
        from_group = self.session.get(Group, from_group_id)

        student.group_id = to_group_id
        self.session.add(student)
        self.session.commit()
        self.session.refresh(student)

        #сохраняем названия групп для сообщения
        student._from_group_name = from_group.name if from_group else "без группы"
        student._to_group_name = to_group.name

        return student
    
    def poluchit_studentov_gruppy(self, group_id: int) -> List[Student]:
        #получение всех студентов конкретной группы
        group = self.session.get(Group, group_id)
        if not group:
            raise GroupNotFoundError(group_id)
        
        studenty = self.session.exec(
            select(Student).where(Student.group_id == group_id)
        ).all()
        return studenty