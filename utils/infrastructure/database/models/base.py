#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-07-25 16:32:14 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from __future__ import annotations

from typing import TypeVar
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.util import immutabledict

from utils.infrastructure.database.models.mixins import (
    IDMixin,
    TimestampMixin,
    SoftDeleteMixin,
)


class Base(DeclarativeBase):
    pass


Base.metadata.naming_convention = immutabledict(
    {
        "ix": "ix_%(column_0_name)s",
        "uq": "uq_%(table_name)s_%(column_0_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s",
        "pk": "pk_%(table_name)s",
    }
)


class BaseModel(
    IDMixin,
    TimestampMixin,
    SoftDeleteMixin,
    Base,
):
    """
    ORM基础模型。

    提供：

        - id
        - created_at
        - updated_at
        - deleted_at


    不负责：

        - CRUD
        - 查询
        - 缓存
        - 序列化
        - 分页
        - 事务
    """

    __abstract__ = True


    __table_args__ = {
        "mysql_engine": "InnoDB",
        "mysql_charset": "utf8mb4",
        "mysql_collate": "utf8mb4_unicode_ci",
    }


TModel = TypeVar(
    "TModel",
    bound=BaseModel
)


if __name__ == "__main__":
    pass