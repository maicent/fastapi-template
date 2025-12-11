"""物品业务逻辑服务"""
from typing import List, Optional

from app.packages.items.schemas import Item, ItemCreate, ItemUpdate


class ItemService:
    """物品服务类"""
    
    def __init__(self):
        # 模拟数据库（实际项目中应该注入数据库会话）
        self.items_db: List[Item] = []
    
    def get_items(self, skip: int = 0, limit: int = 10) -> List[Item]:
        """获取物品列表"""
        return self.items_db[skip: skip + limit]
    
    def get_item(self, item_id: int) -> Optional[Item]:
        """根据ID获取物品"""
        for item in self.items_db:
            if item.id == item_id:
                return item
        return None
    
    def create_item(self, item: ItemCreate) -> Item:
        """创建新物品"""
        new_id = max([i.id for i in self.items_db], default=0) + 1
        new_item = Item(id=new_id, **item.model_dump())
        self.items_db.append(new_item)
        return new_item
    
    def update_item(self, item_id: int, item: ItemUpdate) -> Optional[Item]:
        """更新物品"""
        for idx, existing_item in enumerate(self.items_db):
            if existing_item.id == item_id:
                update_data = item.model_dump(exclude_unset=True)
                updated_item = existing_item.model_copy(update=update_data)
                self.items_db[idx] = updated_item
                return updated_item
        return None
    
    def delete_item(self, item_id: int) -> bool:
        """删除物品"""
        for idx, item in enumerate(self.items_db):
            if item.id == item_id:
                self.items_db.pop(idx)
                return True
        return False


# 创建服务实例（实际项目中可以使用依赖注入）
item_service = ItemService()

