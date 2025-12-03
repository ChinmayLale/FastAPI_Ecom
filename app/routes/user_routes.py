from fastapi import APIRouter, Body, Depends
from controllers.user_controller import user_controller
from middleware.auth import auth_middleware
from typing import Dict

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/", dependencies=[Depends(auth_middleware)])
async def get_all_users():
    return user_controller.get_users()



@router.get("/{user_id}", dependencies=[Depends(auth_middleware)])
async def get_user(user_id: str):
    return user_controller.get_user(user_id)



@router.post("/", dependencies=[Depends(auth_middleware)])
async def create_user(data: dict):
    return user_controller.create_user(data)

@router.post("/")
async def create_user(
    data: Dict = Body(...),              # request body
    user=Depends(auth_middleware)        # dependency returns user info
):
    return user_controller.create_user(data , user)