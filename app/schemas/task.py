from pydantic import BaseModel,Field,ConfigDict
from datetime import datetime

class TaskCreate(BaseModel):
    title : str = Field(min_length=1,max_length=200)
    description : str | None = None
    
class TaskUpdate(BaseModel):
    title : str | None = Field(min_length=1,max_length=200)
    description : str | None = None
    completed : bool | None = None

class TaskResponce(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id : int
    title : str
    description : str
    completed : bool
    user_id : int
    created_at : datetime