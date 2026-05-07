from sqlmodel import Session, select
from typing import List, Optional
from models.group import Group
from schemas.group import GroupCreate, GroupUpdate
from core.exception import GroupNotFoundError, GroupNameAlreadyExistsError

#здесь все аналогично api/services/student
class GroupService:
    
    def __init__(self, session: Session):
        self.session = session
    
    def sozdat_gruppu(self, group_data: GroupCreate) -> Group:
        #проверяем не занято ли название группы
        sushestvuyushaya_gruppa = self.session.exec(
            select(Group).where(Group.name == group_data.name)
        ).first()
        
        if sushestvuyushaya_gruppa:
            raise GroupNameAlreadyExistsError(group_data.name)
        
        group = Group(**group_data.model_dump())
        self.session.add(group)
        self.session.commit()
        self.session.refresh(group)
        return group
    
    def poluchit_gruppu(self, group_id: int) -> Group:
        group = self.session.get(Group, group_id)
        if not group:
            raise GroupNotFoundError(group_id)
        return group
    
    def poluchit_vse_gruppy(self, skip: int = 0, limit: int = 100) -> List[Group]:
        gruppy = self.session.exec(
            select(Group).offset(skip).limit(limit)
        ).all()
        return gruppy
    
    def obnovit_gruppu(self, group_id: int, group_data: GroupUpdate) -> Group:
        group = self.poluchit_gruppu(group_id)
        
        # рри смене названия группы проверяем уникальность
        if group_data.name and group_data.name != group.name:
            sushestvuyushaya = self.session.exec(
                select(Group).where(Group.name == group_data.name)
            ).first()
            if sushestvuyushaya:
                raise GroupNameAlreadyExistsError(group_data.name)
        
        update_data = group_data.model_dump(exclude_unset=True)
        for pole, znachenie in update_data.items():
            setattr(group, pole, znachenie)
        
        self.session.add(group)
        self.session.commit()
        self.session.refresh(group)
        return group
    
    def udalit_gruppu(self, group_id: int) -> None:
        #при удалении группы студенты остаются, но без группы
        group = self.poluchit_gruppu(group_id)
        
        # отвязываем студентов от удаляемой группы
        for student in group.students:
            student.group_id = None
            self.session.add(student)
        
        self.session.delete(group)
        self.session.commit()
    
    def poluchit_gruppu_so_studentami(self, group_id: int) -> Group:
        group = self.poluchit_gruppu(group_id)
        self.session.refresh(group, attribute_names=["students"])
        return group