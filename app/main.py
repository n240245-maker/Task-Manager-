from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(
    title="Task Manager API",
    summary="Hey there..! you can  manage your tasks here..",
    description="This is a Task Manger API build for managing your daily tasks by FastAPI..! "
)
    

@app.get("/")
def home():
    return {
        "message":"Welcome to TaskManager API",
        "status":"success"
    }
