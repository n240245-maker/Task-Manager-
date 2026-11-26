
from sqlalchemy.orm import Session

from app.schemas.task import TaskCreate, TaskUpdate
from app.services.task import TaskService


def create_task_controller(
    task_data: TaskCreate,
    db: Session,
    user_id: int,
):
    task_service = TaskService(db)
    return task_service.create_task(
        task_data.model_dump(),
        user_id,
    )


def get_all_tasks_controller(
    db: Session,
    user_id: int,
):
    task_service = TaskService(db)
    return task_service.get_all_tasks(user_id)


def get_task_controller(
    task_id: int,
    db: Session,
    user_id: int,
):
    task_service = TaskService(db)
    return task_service.get_task(
        task_id=task_id,
        user_id=user_id,
    )


def update_task_controller(
    task,
    update_data: TaskUpdate,
    db: Session,
):
    task_service = TaskService(db)
    return task_service.update_task(
        task,
        update_data.model_dump(exclude_unset=True),
    )


def delete_task_controller(task, db: Session):
    task_service = TaskService(db)
    return task_service.delete_task(task)
