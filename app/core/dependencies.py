from fastapi import Depends,HTTPException,status
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from sqlalchemy.orm import session


from app.database.dependencies import get_db
from app.repositories.user import UserRepository
from app.core.security import verify_access_token

bearer_scheme = HTTPBearer()
def get_current_user(
    credentials : HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db : session = Depends(get_db),
):
    token = credentials.credentials
    
    payload = verify_access_token(token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"ww-Authenticate":"Bearer"},
        )
    user_id = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload",
            headers={"WWW-Authenticate": "Bearer"},
        )

    
    user_repository = UserRepository(db)
    user = user_repository.get_by_id(int(user_id)) 
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    return user
