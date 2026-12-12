from sqlalchemy.orm import Session
from sqlalchemy import select

from models.task_model import Task


# CREATE
def create_task(db: Session, task):

    new_task = Task(
        title=task.title,
        status=task.status,
        user_id=task.user_id    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


# READ ALL
def get_tasks(db: Session):

    statement = select(Task)

    result = db.scalars(statement).all()

    return result


# READ BY ID
def get_task(db: Session, task_id: int):

    statement = select(Task).where(Task.id == task_id)

    result = db.scalar(statement)

    return result


# READ BY STATUS
def get_task_status(db: Session, status: str):

    statement = select(Task).where(Task.status == status)

    result = db.scalars(statement).all()

    return result


# UPDATE
def update_task(db: Session, task_id: int, updated_task):

    task = get_task(db, task_id)

    if task is None:
        return None

    task.title = updated_task.title
    task.status = updated_task.status
    task.idUser = updated_task.idUser

    db.commit()
    db.refresh(task)

    return task


# DELETE
def delete_task(db: Session, task_id: int):

    task = get_task(db, task_id)

    if task is None:
        return False

    db.delete(task)
    db.commit()

    return True