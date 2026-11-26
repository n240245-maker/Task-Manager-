from sqlalchemy.orm import Session

from app.schemas.user import UserCreate,UserLogin
from app.services.user import UserService


def register_user_controller(
    user_data : UserCreate,
    db : Session,
):
    user_service = UserService(db)
    
    user = user_service.register_user(
        user_data.model_dump()
    )
    
    return user

def login_user_controller(
    user_data : UserLogin,
    db : Session,
):
    user_service = UserService(db)
    result = user_service.login_user(
        username=user_data.username,
        password=user_data.password
    )
    return result