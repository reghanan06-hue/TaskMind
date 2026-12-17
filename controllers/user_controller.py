from fastapi import HTTPException, Depends
from sqlalchemy.orm import Session
from schemas.user_schema import UserCreate, UserUpdate, UserLogin
from services import user_service
from database.connection import get_db

# CREATE
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    new_user = user_service.create_user(db, user)

    if new_user is None:
        raise HTTPException(
            status_code=409,
            detail="User name or email already exists"
        )

    return {
        "message": "User created successfully",
        "user": new_user
    }

#READ ALL
def get_users(db: Session = Depends(get_db)):
    users = user_service.get_users(db)

    return [
        {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "age": user.age
        }
        for user in users
    ]

# READ BY ID
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = user_service.get_user(db, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "age": user.age
    }



# UPDATE
def update_user(
    user_id: int,
    updated_user: UserUpdate,
    db: Session = Depends(get_db)
):
    user = user_service.update_user(db, user_id, updated_user)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "message": "User updated successfully",
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "age": user.age
        }
    }

# DELETE
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    deleted = user_service.delete_user(db, user_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "message": "User deleted successfully",
        "id": user_id
    }

  
  # LOGIN
def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):
    logged_user = user_service.login_user(
        db,
        user.email,
        user.password
    )

    if logged_user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    return {
        "message": "Login successful",
        "user": {
            "id": logged_user.id,
            "name": logged_user.name,
            "email": logged_user.email,
            "age": logged_user.age
        }
    }