from sqlalchemy.orm import Session
from sqlalchemy import select, or_
from models.user_model import User
from utils.security import hash_password,verify_password


# CREATE
def create_user(db: Session, user):

    # Check if email or name already exists
    statement = select(User).where(
        or_(
            User.email.ilike(user.email),
            User.name.ilike(user.name)
        )
    )

    existing_user = db.scalar(statement)

    if existing_user:
        return None

    new_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password),
        age=user.age,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# READ ALL
def get_users(db: Session):

    statement = select(User)

    result = db.scalars(statement).all()

    return result


# READ BY ID
def get_user(db: Session, user_id: int):

    statement = select(User).where(User.id == user_id)

    result = db.scalar(statement)

    return result


# UPDATE
def update_user(db: Session, user_id: int, updated_user):

    user = get_user(db, user_id)

    if user is None:
        return None

    # Check if another user has the same email or name
    statement = select(User).where(
        or_(
            User.email.ilike(updated_user.email),
            User.name.ilike(updated_user.name)
        ),
        User.id != user_id
    )

    existing_user = db.scalar(statement)

    if existing_user:
        return None

    user.name = updated_user.name
    user.email = updated_user.email
    user.age = updated_user.age

    db.commit()
    db.refresh(user)

    return user


# DELETE
def delete_user(db: Session, user_id: int):

    user = get_user(db, user_id)

    if user is None:
        return False

    db.delete(user)
    db.commit()

    return True

    # LOGIN
def login_user(db: Session, email: str, password: str):

    statement = select(User).where(
        User.email.ilike(email)
    )

    user = db.scalar(statement)

    if user is None:
        return None

    if not verify_password(password, user.password):
        return None

    return user