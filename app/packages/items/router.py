"""物品路由"""
from typing import List
from fastapi import APIRouter, HTTPException, status

from app.packages.items.schemas import Item, ItemCreate, ItemUpdate
from app.packages.items.service import item_service


router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=List[Item])
async def read_items(skip: int = 0, limit: int = 10):
    """获取物品列表"""
    return item_service.get_items(skip=skip, limit=limit)


@router.get("/{item_id}", response_model=Item)
async def read_item(item_id: int):
    """根据ID获取物品"""
    item = item_service.get_item(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"物品 ID {item_id} 未找到"
        )
    return item


@router.post("/", response_model=Item, status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemCreate):
    """创建新物品"""
    return item_service.create_item(item)


@router.put("/{item_id}", response_model=Item)
async def update_item(item_id: int, item: ItemUpdate):
    """更新物品"""
    updated_item = item_service.update_item(item_id, item)
    if not updated_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"物品 ID {item_id} 未找到"
        )
    return updated_item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: int):
    """删除物品"""
    success = item_service.delete_item(item_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"物品 ID {item_id} 未找到"
        )

