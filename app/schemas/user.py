from pydantic import BaseModel,EmailStr,Field,ConfigDict
from datetime import datetime

class UserCreate(BaseModel):
    username : str = Field(min_length=3,max_length=50)
    email : EmailStr
    password: str = Field(min_length=8)
    
class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id : int 
    username : str 
    email : EmailStr
    created_at : datetime

class UserLogin(BaseModel):
    username : str
    password : str
    
class TokenResponce(BaseModel):
    access_token : str
    token_type : str 