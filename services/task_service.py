
from sqlalchemy.orm import Session
from sqlalchemy import select

from models.task_model import Task


# CREATE
def create_task(db: Session, task, current_user):

    new_task = Task(
        title=task.title,
        status=task.status,
        user_id=current_user.id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


# READ ALL - ONLY CURRENT USER
def get_tasks(db: Session, current_user):

    statement = select(Task).where(
        Task.user_id == current_user.id
    )

    return db.scalars(statement).all()


# READ BY ID - ONLY CURRENT USER
def get_task(db: Session, task_id: int, current_user):

    statement = select(Task).where(
        Task.id == task_id,
        Task.user_id == current_user.id
    )

    return db.scalar(statement)


# READ BY STATUS - ONLY CURRENT USER
def get_task_status(db: Session, status: str, current_user):

    statement = select(Task).where(
        Task.status == status,
        Task.user_id == current_user.id
    )

    return db.scalars(statement).all()


# UPDATE - ONLY CURRENT USER
def update_task(db: Session, task_id: int, updated_task, current_user):

    task = get_task(db, task_id, current_user)

    if task is None:
        return None

    task.title = updated_task.title
    task.status = updated_task.status

    db.commit()
    db.refresh(task)

    return task


# DELETE - ONLY CURRENT USER
def delete_task(db: Session, task_id: int, current_user):

    task = get_task(db, task_id, current_user)

    if task is None:
        return False

    db.delete(task)
    db.commit()

    return True
