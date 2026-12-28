from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate
from app.core.security import verify_password,create_access_token,hash_password

class AuthService:
    @staticmethod
    def register(db:Session,user:UserCreate):
        existing_user=UserRepository.get_user_by_email(db,user.email)

        if existing_user :
            raise ValueError("Email already exists")
        hashed_password=hash_password(user.password)
        return UserRepository.create(
            db=db,
            name=user.name,
            email=user.email,
            password_hash=hashed_password
        )
        
    @staticmethod
    def login(db,email :str,password:str):
        user=UserRepository.get_user_by_email(db,email)

        if user is None:
            return None
        if not verify_password(password,user.password_hash):
            return None

        access_token=create_access_token(
            {"sub":str(user.id)}
        )
        return{
            "access_token":access_token,
            "token_type":"bearer",
            "User":user
        }