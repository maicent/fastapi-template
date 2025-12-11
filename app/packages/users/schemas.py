"""用户相关的Pydantic schemas"""
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    """用户基础模型"""
    email: EmailStr = Field(..., description="用户邮箱")
    username: str = Field(..., description="用户名", min_length=3, max_length=50)
    full_name: Optional[str] = Field(None, description="全名", max_length=100)
    is_active: bool = Field(default=True, description="是否激活")


class UserCreate(UserBase):
    """创建用户的模型"""
    password: str = Field(..., description="密码", min_length=6)


class UserUpdate(BaseModel):
    """更新用户的模型（所有字段可选）"""
    email: Optional[EmailStr] = None
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    full_name: Optional[str] = Field(None, max_length=100)
    password: Optional[str] = Field(None, min_length=6)
    is_active: Optional[bool] = None


class User(UserBase):
    """完整的用户模型"""
    id: int = Field(..., description="用户ID")
    
    class Config:
        from_attributes = True


class UserInDB(User):
    """数据库中的用户模型（包含密码哈希）"""
    hashed_password: str

