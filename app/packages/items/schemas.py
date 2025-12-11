"""物品相关的Pydantic schemas"""
from typing import Optional
from pydantic import BaseModel, Field


class ItemBase(BaseModel):
    """物品基础模型"""
    name: str = Field(..., description="物品名称", min_length=1, max_length=100)
    description: Optional[str] = Field(None, description="物品描述", max_length=500)
    price: float = Field(..., description="物品价格", ge=0)
    quantity: int = Field(default=0, description="库存数量", ge=0)


class ItemCreate(ItemBase):
    """创建物品的模型"""
    pass


class ItemUpdate(BaseModel):
    """更新物品的模型（所有字段可选）"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = Field(None, ge=0)
    quantity: Optional[int] = Field(None, ge=0)


class Item(ItemBase):
    """完整的物品模型"""
    id: int = Field(..., description="物品ID")
    
    class Config:
        from_attributes = True

