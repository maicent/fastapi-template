"""用户业务逻辑服务"""
from typing import List, Optional

from app.packages.users.schemas import User, UserCreate, UserUpdate, UserInDB
from app.core.security import get_password_hash


class UserService:
    """用户服务类"""
    
    def __init__(self):
        # 模拟数据库（实际项目中应该注入数据库会话）
        self.users_db: List[UserInDB] = []
    
    def get_users(self, skip: int = 0, limit: int = 10) -> List[User]:
        """获取用户列表"""
        return [
            User(**user.model_dump(exclude={"hashed_password"}))
            for user in self.users_db[skip: skip + limit]
        ]
    
    def get_user(self, user_id: int) -> Optional[User]:
        """根据ID获取用户"""
        for user in self.users_db:
            if user.id == user_id:
                return User(**user.model_dump(exclude={"hashed_password"}))
        return None
    
    def get_user_by_email(self, email: str) -> Optional[UserInDB]:
        """根据邮箱获取用户（包含密码）"""
        for user in self.users_db:
            if user.email == email:
                return user
        return None
    
    def create_user(self, user: UserCreate) -> User:
        """创建新用户"""
        # 检查邮箱是否已存在
        if self.get_user_by_email(user.email):
            raise ValueError("邮箱已被注册")
        
        new_id = max([u.id for u in self.users_db], default=0) + 1
        hashed_password = get_password_hash(user.password)
        
        user_data = user.model_dump(exclude={"password"})
        new_user = UserInDB(
            id=new_id,
            hashed_password=hashed_password,
            **user_data
        )
        self.users_db.append(new_user)
        
        return User(**new_user.model_dump(exclude={"hashed_password"}))
    
    def update_user(self, user_id: int, user: UserUpdate) -> Optional[User]:
        """更新用户"""
        for idx, existing_user in enumerate(self.users_db):
            if existing_user.id == user_id:
                update_data = user.model_dump(exclude_unset=True)
                
                # 如果更新密码，需要哈希
                if "password" in update_data:
                    update_data["hashed_password"] = get_password_hash(update_data.pop("password"))
                
                updated_user = existing_user.model_copy(update=update_data)
                self.users_db[idx] = updated_user
                return User(**updated_user.model_dump(exclude={"hashed_password"}))
        return None
    
    def delete_user(self, user_id: int) -> bool:
        """删除用户"""
        for idx, user in enumerate(self.users_db):
            if user.id == user_id:
                self.users_db.pop(idx)
                return True
        return False


# 创建服务实例（实际项目中可以使用依赖注入）
user_service = UserService()

