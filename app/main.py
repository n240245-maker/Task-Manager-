from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse
from app.core.exceptions import (
    UserAlreadyExistsException,
    EmailAlreadyExistsException,
    InvalidCredentialsException
)
from app.routers.auth import router as auth_router
from app.routers.tasks import router as task_router

app = FastAPI(
    title="Task Manager API",
    summary="Hey there..! you can  manage your tasks here..",
    description="This is a Task Manger API build for managing your daily tasks by FastAPI..! "
)
    
@app.exception_handler(UserAlreadyExistsException)
async def user_exists_exception_handler(
    request : Request,
    exc : UserAlreadyExistsException,
):
    return JSONResponse(
        status_code=409,
        content={
            "detail" : str(exc)
        },
    )
    
@app.exception_handler(EmailAlreadyExistsException)
async def user_exists_exception_handler(
    request : Request,
    exc : EmailAlreadyExistsException,
):
    return JSONResponse(
        status_code=409,
        content={
            "detail" : str(exc)
        },
    )
    
    
@app.exception_handler(InvalidCredentialsException)
async def invalid_credentials_exception_handler(
    request: Request,
    exc: InvalidCredentialsException,
):
    return JSONResponse(
        status_code=401,
        content={"detail": str(exc)},
    )

app.include_router(auth_router)
app.include_router(task_router)


@app.get("/")
def home():
    return {
        "message":"Welcome to TaskManager API",
        "status":"success"
    }

