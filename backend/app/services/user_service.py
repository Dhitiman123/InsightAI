from sqlalchemy.orm import Session
from app.crud.user import create_user,get_user_by_email
from app.core.security import hash_password
from app.schemas.user import UserCreate

def register_user(
        db:Session,
        user:UserCreate
):
    existing_user=get_user_by_email(db,user.email)
    if(existing_user):
        raise ValueError("Email already exists")
    hashed_password=hash_password(user.password)

    return create_user(
        db=db,
        name=user.name,
        email=user.email,
        password_hash=hashed_password
    )
