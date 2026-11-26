from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.core.dependencies import get_current_user
from app.controllers.auth import register_user_controller,login_user_controller
from app.schemas.user import UserCreate,UserResponse,TokenResponce,UserLogin

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_user(
    user_data : UserCreate,
    db : Session = Depends(get_db),
):
    return register_user_controller(
        user_data,
        db,
    )
    
@router.post(
    "/login",
    response_model=TokenResponce,
    status_code=status.HTTP_200_OK,
)
def login_user(
    user_data : UserLogin,
    db : Session = Depends(get_db),
):
    return login_user_controller(user_data,db)

@router.get(
    "/me",
    response_model = UserResponse,
    status_code=status.HTTP_200_OK,
)
def get_my_profile(
    current_user = Depends(get_current_user),
):
    return current_user
