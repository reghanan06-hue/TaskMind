
from sqlalchemy.orm import Session
from sqlalchemy import select

from models.profile_model import Profile


# CREATE
def create_profile(db: Session, profile):

    new_profile = Profile(
        name=profile.name,
        bio=profile.bio,
        city=profile.city,
        country=profile.country,
        user_id=profile.user_id
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return new_profile


# READ BY ID
def get_profile(db: Session, profile_id: int):

    statement = select(Profile).where(
        Profile.id == profile_id
    )

    result = db.scalar(statement)

    return result


# UPDATE
def update_profile(db: Session, profile_id: int, updated_profile):

    profile = get_profile(db, profile_id)

    if profile is None:
        return None

    profile.name = updated_profile.name
    profile.bio = updated_profile.bio
    profile.city = updated_profile.city
    profile.country = updated_profile.country

    db.commit()
    db.refresh(profile)

    return profile


# DELETE PROFILE AND USER
def delete_profile(db: Session, profile_id: int):

    profile = get_profile(db, profile_id)

    if profile is None:
        return False

#     db.delete(profile)

    db.delete(profile.user)
    db.commit()

    return True