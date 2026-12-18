#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: schema.py
# @created time: 2026-08-05 18:22:05 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from typing import TypeVar
from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    """
    所有业务 Schema 基类。

    提供：
    - ORM 对象转换支持
    - 统一配置
    """

    model_config = ConfigDict(
        from_attributes=True,
        use_enum_values=False
    )

    def create_data(self) -> dict:
        """
        创建对象使用的数据。
        """
        return self.model_dump(
            exclude_none=True,
        )

    def update_data(self) -> dict:
        """
        更新对象使用的数据。
        只返回用户真正提交的字段。
        """
        return self.model_dump(
            exclude_unset=True,
            exclude_none=True,
        )


TSchema = TypeVar(
    "TSchema",
    bound=BaseSchema
)


if __name__ == "__main__":
    pass