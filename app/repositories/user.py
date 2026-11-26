from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.user import User
class UserRepository:
    def __init__(self,db : Session):
        self.db = db
    
    def get_by_username(self,username : str):
        statement = select(User).where(User.username == username)
        result = self.db.execute(statement)
        return result.scalar_one_or_none()
    
    def get_by_email(self,email : str):
        statement = select(User).where(User.email == email)
        result = self.db.execute(statement)

        return result.scalar_one_or_none()
    
    def create(self,user_data : dict):
        user = User(**user_data)
        
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        
        return user
    
    def get_by_id(self, user_id: int):
        statement = select(User).where(User.id == user_id)
        result = self.db.execute(statement)
        return result.scalar_one_or_none()