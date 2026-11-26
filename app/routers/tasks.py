from fastapi import APIRouter,status,HTTPException,Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.core.dependencies import get_current_user

from app.schemas.task import TaskCreate,TaskUpdate,TaskResponce

from app.controllers.task import (
    create_task_controller,
    update_task_controller,
    delete_task_controller,
    get_task_controller,
    get_all_tasks_controller
)

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"],
)


#CREATE TASK
@router.post(
    "/",
    response_model=TaskResponce,
    status_code=status.HTTP_201_CREATED,
)
def create_task(
    task_data : TaskCreate,
    db : Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    return create_task_controller(
        task_data,
        db,
        current_user.id
    )


@router.get(
    "/",
    response_model=list[TaskResponce],
    status_code=status.HTTP_200_OK,
)
def get_all_tasks(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return get_all_tasks_controller(
        db,
        current_user.id,
    )
    
# GET SINGLE TASK
@router.get(
    "/{task_id}",
    response_model=TaskResponce,
    status_code=status.HTTP_200_OK,
)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    task = get_task_controller(
        task_id,
        db,
        current_user.id,
    )

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    return task


# UPDATE TASK
@router.put(
    "/{task_id}",
    response_model=TaskResponce,
    status_code=status.HTTP_200_OK,
)
def update_task(
    task_id: int,
    update_data: TaskUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    task = get_task_controller(
        task_id,
        db,
        current_user.id,
    )

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    return update_task_controller(
        task,
        update_data,
        db,
    )


# DELETE TASK
@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    task = get_task_controller(
        task_id,
        db,
        current_user.id,
    )

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    delete_task_controller(task, db)
    return None