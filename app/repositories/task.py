
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.task import Task


class TaskRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, task_data: dict):
        task = Task(**task_data)

        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)

        return task

    def get_all_by_user(self, user_id: int):
        statement = select(Task).where(
            Task.user_id == user_id
        )

        result = self.db.execute(statement)
        return result.scalars().all()

    def get_by_id(self, task_id: int, user_id: int):
        statement = select(Task).where(
            Task.id == task_id,
            Task.user_id == user_id,
        )

        result = self.db.execute(statement)
        return result.scalar_one_or_none()

    def update(self, task, update_data: dict):
        for key, value in update_data.items():
            setattr(task, key, value)

        self.db.commit()
        self.db.refresh(task)

        return task

    def delete(self, task):
        self.db.delete(task)
        self.db.commit()
