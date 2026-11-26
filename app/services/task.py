
from sqlalchemy.orm import Session

from app.repositories.task import TaskRepository


class TaskService:

    def __init__(self, db: Session):
        self.task_repository = TaskRepository(db)

    # CREATE TASK
    def create_task(self, task_data: dict, user_id: int):
        task_data["user_id"] = user_id

        return self.task_repository.create(task_data)

    # GET ALL TASKS
    def get_all_tasks(self, user_id: int):
        return self.task_repository.get_all_by_user(user_id)

    # GET SINGLE TASK
    def get_task(self, task_id: int, user_id: int):
        return self.task_repository.get_by_id(
            task_id,
            user_id,
        )

    # UPDATE TASK
    def update_task(self, task, update_data: dict):
        return self.task_repository.update(
            task,
            update_data,
        )

    # DELETE TASK
    def delete_task(self, task):
        return self.task_repository.delete(task)
