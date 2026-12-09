from fastapi import HTTPException, Depends
from sqlalchemy.orm import Session

from schemas.task_schema import TaskCreate, TaskUpdate
from services import task_service
from database.connection import get_db


# CREATE
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db)
):
    new_task = task_service.create_task(db, task)

    return {
        "message": "Task created successfully",
        "task": new_task
    }


# READ ALL
def get_tasks(db: Session = Depends(get_db)):
    return task_service.get_tasks(db)


# READ BY ID
def get_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = task_service.get_task(db, task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


# UPDATE
def update_task(
    task_id: int,
    updated_task: TaskUpdate,
    db: Session = Depends(get_db)
):
    task = task_service.update_task(db, task_id, updated_task)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "message": "Task updated successfully",
        "task": task
    }


# DELETE
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    deleted = task_service.delete_task(db, task_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "message": "Task deleted successfully"
    }


# FILTER BY STATUS
def get_task_status(
    status: str,
    db: Session = Depends(get_db)
):
    tasks = task_service.get_task_status(db, status)

    if not tasks:
        raise HTTPException(
            status_code=404,
            detail="No tasks found with this status"
        )

    return tasks