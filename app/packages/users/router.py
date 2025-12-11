"""用户路由"""
from typing import List
from fastapi import APIRouter, HTTPException, status

from app.packages.users.schemas import User, UserCreate, UserUpdate
from app.packages.users.service import user_service


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=List[User])
async def read_users(skip: int = 0, limit: int = 10):
    """获取用户列表"""
    return user_service.get_users(skip=skip, limit=limit)


@router.get("/{user_id}", response_model=User)
async def read_user(user_id: int):
    """根据ID获取用户"""
    user = user_service.get_user(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"用户 ID {user_id} 未找到"
        )
    return user


@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    """创建新用户"""
    try:
        return user_service.create_user(user)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.put("/{user_id}", response_model=User)
async def update_user(user_id: int, user: UserUpdate):
    """更新用户"""
    updated_user = user_service.update_user(user_id, user)
    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"用户 ID {user_id} 未找到"
        )
    return updated_user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int):
    """删除用户"""
    success = user_service.delete_user(user_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"用户 ID {user_id} 未找到"
        )

