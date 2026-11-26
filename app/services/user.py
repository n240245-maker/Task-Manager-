from sqlalchemy.orm import Session

from app.repositories.user import UserRepository
from app.core.security import hash_password,verify_password,create_access_token

from app.core.exceptions import (
    UserAlreadyExistsException,
    EmailAlreadyExistsException,
    InvalidCredentialsException
)

class UserService:
    def __init__(self , db : Session):
        self.user_repository = UserRepository(db)
        
    def register_user(self,user_data : dict):
        
        existing_user = self.user_repository.get_by_username(
            user_data["username"]
        )
        
        if existing_user:
            raise UserAlreadyExistsException("Username already exists..")
        
        existing_email = self.user_repository.get_by_email(
            user_data["email"]
        )
        
        if existing_email:
            raise EmailAlreadyExistsException("Email already exists")
        
        hashed_password = hash_password(user_data["password"])
        
        new_user_data = {
            "username" : user_data["username"],
            "email" : user_data["email"],
            "password_hash" : hashed_password
        }
        
        user = self.user_repository.create(new_user_data)
        return user
    
    def login_user(self,username : str,password : str):
        user = self.user_repository.get_by_username(username)
        if not user:
            raise InvalidCredentialsException("Invalid username or password ")
        is_password_valid = verify_password(
            password,
            user.password_hash
        )
        
        if not is_password_valid:
            raise InvalidCredentialsException("Invalid username or password")
        
        access_token = create_access_token(
            data={"sub" : str(user.id)}
        )
        
        return {
            "access_token" : access_token,
            "token_type" : "bearer"
        }