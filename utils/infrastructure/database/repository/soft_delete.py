#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: soft_delete.py
# @created time: 2026-07-25 18:26:02 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from __future__ import annotations


from sqlalchemy import update

from common.funcs import utc_now

from utils.infrastructure.database.repository.base import (
    TModel,
    TStmt,
    BaseRepository,
)


class SoftDeleteRepository(
    BaseRepository[TModel]
):
    """
    软删除Repository。


    自动过滤：

        deleted_at IS NULL


    delete():

        转换为软删除


    restore():

        恢复数据
    """


    def _prepare_stmt(
        self,
        stmt: TStmt,
    ) -> TStmt:
        """
        自动添加未删除条件。
        """

        stmt = super()._prepare_stmt(
            stmt
        )

        return stmt.where(
            self.model.deleted_at.is_(None)
        )


    async def delete(
        self,
        *conditions,
    ) -> int:
        """
        软删除。

        不执行 DELETE。

        更新：

            deleted_at = utc_now()
        """

        return await self.update(
            {
                "deleted_at": utc_now()
            },
            *conditions,
        )


    async def restore(
        self,
        *conditions,
    ) -> int:
        """
        恢复删除数据。
        """

        stmt = (
            update(self.model)
            .where(*conditions)
            .values(
                deleted_at=None
            )
        )

        result = await self.session.execute(
            stmt
        )

        return result.rowcount or 0


    async def hard_delete(
        self,
        *conditions,
    ) -> int:
        """
        永久删除。

        谨慎使用。
        """

        return await super().delete(
            *conditions
        )


if __name__ == "__main__":
    pass