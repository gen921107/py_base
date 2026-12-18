#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: soft_delete.py
# @created time: 2026-07-25 17:07:41 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from datetime import datetime

from sqlalchemy import DateTime
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from common.funcs import utc_now


class SoftDeleteMixin:
    """
    软删除Mixin。

    提供软删除能力。

    不负责：
        - 查询过滤
        - CRUD
    """


    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        default=None,
        index=True,
        comment="删除时间",
    )


    @property
    def is_deleted(self) -> bool:
        """
        是否已经删除。
        """
        return self.deleted_at is not None


    def soft_delete(self) -> None:
        """
        标记删除。
        """
        self.deleted_at = utc_now()


    def restore(self) -> None:
        """
        恢复数据。
        """
        self.deleted_at = None


if __name__ == "__main__":
    pass