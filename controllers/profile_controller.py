
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database.connection import get_db

from schemas.profile_schema import (
    ProfileCreate,
    ProfileUpdate,
    ProfileResponse
)
from services.profile_service import (
    create_profile,
    get_profile,
    update_profile,
    delete_profile
)

router = APIRouter(
    prefix="/profiles",
    tags=["Profiles"]
)


# CREATE PROFILE
@router.post("/", response_model=ProfileResponse,
             status_code=status.HTTP_201_CREATED)
def create(profile: ProfileCreate, db: Session = Depends(get_db)):

    new_profile = create_profile(db, profile)

    return new_profile


# GET PROFILE BY ID
@router.get("/{profile_id}", response_model=ProfileResponse)
def read_profile(profile_id: int, db: Session = Depends(get_db)):

    profile = get_profile(db, profile_id)

    if profile is None:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return profile


# UPDATE PROFILE
@router.put("/{profile_id}", response_model=ProfileResponse)
def edit_profile(
    profile_id: int,
    updated_profile: ProfileUpdate,
    db: Session = Depends(get_db)
):

    profile = update_profile(db, profile_id, updated_profile)

    if profile is None:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return profile


# DELETE PROFILE
@router.delete("/{profile_id}")
def remove_profile(profile_id: int, db: Session = Depends(get_db)):

    deleted = delete_profile(db, profile_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return {"message": "Profile deleted successfully"}
