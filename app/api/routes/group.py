from fastapi import APIRouter, Depends, Query, status
from sqlmodel import Session
from typing import List

from database import get_session
from services.group import GroupService
from schemas.group import GroupCreate, GroupUpdate, GroupResponse, GroupWithStudents
from schemas.common import MessageResponse

router = APIRouter(prefix="/groups", tags=["Groups"])

@router.post("/", response_model=GroupResponse, status_code=status.HTTP_201_CREATED)
def sozdat_gruppu(
    group_data: GroupCreate,
    session: Session = Depends(get_session)
):
    service = GroupService(session)
    return service.sozdat_gruppu(group_data)


@router.get("/{group_id}", response_model=GroupWithStudents)
def poluchit_gruppu_po_id(
    group_id: int,
    session: Session = Depends(get_session)
):
    service = GroupService(session)
    group = service.poluchit_gruppu_so_studentami(group_id)
    
    response = GroupWithStudents.model_validate(group)
    response.students_count = len(group.students)
    
    return response


@router.get("/", response_model=List[GroupResponse])
def poluchit_vse_gruppy(
    skip: int = Query(0, ge=0, description="Количество пропускаемых с начала записей"),
    limit: int = Query(100, ge=1, le=100, description="Максимальное количество записей"),
    session: Session = Depends(get_session)
):
    service = GroupService(session)
    gruppy = service.poluchit_vse_gruppy(skip, limit)

    result = []
    for group in gruppy:
        group_dict = group.model_dump()
        group_dict['students_count'] = len(group.students)
        result.append(GroupResponse(**group_dict))

    return result


@router.put("/{group_id}", response_model=GroupResponse)
def obnovit_gruppu(
    group_id: int,
    group_data: GroupUpdate,
    session: Session = Depends(get_session)
):
    service = GroupService(session)
    group = service.obnovit_gruppu(group_id, group_data)
    response = GroupResponse.model_validate(group)
    response.students_count = len(group.students)
    
    return response


@router.delete("/{group_id}", response_model=MessageResponse)
def udalit_gruppu(
    group_id: int,
    session: Session = Depends(get_session)
):
    service = GroupService(session)
    group = service.poluchit_gruppu(group_id)
    group_name = group.name
    service.udalit_gruppu(group_id)
    return MessageResponse(message=f"Группа {group_name} успешно удалена")