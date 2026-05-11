from fastapi import APIRouter, Depends, Query, status
from sqlmodel import Session
from typing import List

from database import get_session
from services.student import StudentService
from schemas.student import StudentCreate, StudentUpdate, StudentResponse, StudentWithGroup
from schemas.common import MessageResponse

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def sozdat_studenta(
    student_data: StudentCreate,
    session: Session = Depends(get_session)
):
    #эндпоинт создания нового студента
    service = StudentService(session)
    return service.sozdat_studenta(student_data)

@router.get("/{student_id}", response_model=StudentWithGroup)
def poluchit_studenta(
    student_id: int,
    session: Session = Depends(get_session)
):
    #эндпоинт получения студента по id
    service = StudentService(session)
    student = service.poluchit_studenta(student_id)
    
    #добавим название группы в ответ
    response = StudentWithGroup.model_validate(student)
    if student.group:
        response.group_name = student.group.name
    
    return response

@router.get("/", response_model=List[StudentResponse])
def poluchit_vseh_studentov(
    skip: int = Query(0, ge=0, description="Количество пропускаемых от начала спика записей"),
    limit: int = Query(100, ge=1, le=100, description="Максимальное количество записей"),
    session: Session = Depends(get_session)
):
    #эндпоинт получения всех студентов
    service = StudentService(session)
    return service.poluchit_vseh_studentov(skip, limit)

@router.put("/{student_id}", response_model=StudentResponse)
def obnovit_studenta(
    student_id: int,
    student_data: StudentUpdate,
    session: Session = Depends(get_session)
):
    # эндпоинт обновления данных студента
    service = StudentService(session)
    return service.obnovit_studenta(student_id, student_data)

@router.delete("/{student_id}", response_model=MessageResponse)
def udalit_studenta(
    student_id: int,
    session: Session = Depends(get_session)
):
    service = StudentService(session)
    student = service.poluchit_studenta(student_id) 
    name = f"{student.last_name} {student.first_name}"
    if student.middle_name:
        name += f" {student.middle_name}"
    
    service.udalit_studenta(student_id)
    return MessageResponse(message=f"Студент {name} успешно удалён", success=True)

@router.post("/{student_id}/groups/{group_id}", response_model=MessageResponse)
def dobavit_studenta_v_gruppu(
    student_id: int,
    group_id: int,
    session: Session = Depends(get_session)
):
    service = StudentService(session)
    service.dobavit_studenta_v_gruppu(student_id, group_id)
    student = service.poluchit_studenta(student_id)
    name = f"{student.last_name} {student.first_name}"
    if student.middle_name:
        name += f" {student.middle_name}"

    return MessageResponse(message=f"Студент {name} успешно добавлен в группу", success=True)

@router.delete("/{student_id}/groups", response_model=MessageResponse)
def udalit_studenta_iz_gruppy(
    student_id: int,
    session: Session = Depends(get_session)
):
    service = StudentService(session)
    student = service.poluchit_studenta(student_id)
    name = f"{student.last_name} {student.first_name}"
    if student.middle_name:
        name += f" {student.middle_name}"
    service.udalit_studenta_iz_gruppy(student_id)

    return MessageResponse(message=f"Студент {name} успешно удален из группы", success=True)

@router.post("/{student_id}/transfer", response_model=StudentResponse)
def perevesti_studenta(
    student_id: int,
    to_group_id: int = Query(..., description="Идентификатор целевой группы"),
    session: Session = Depends(get_session)
):
    service = StudentService(session)
    return service.perevesti_studenta(student_id, to_group_id)

@router.get("/groups/{group_id}/students", response_model=List[StudentResponse])
def poluchit_studentov_v_gruppe(
    group_id: int,
    session: Session = Depends(get_session)
):
    service = StudentService(session)
    return service.poluchit_studentov_gruppy(group_id)