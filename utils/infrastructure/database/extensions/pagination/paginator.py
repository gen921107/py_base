#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: pagination.py
# @created time: 2026-07-25 15:33:02 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc


from __future__ import annotations


from sqlalchemy import func
from sqlalchemy import select
from sqlalchemy.sql import Select

from sqlalchemy.ext.asyncio import AsyncSession


from utils.infrastructure.database.extensions.pagination.params import PaginationParams
from utils.infrastructure.database.extensions.pagination.result import (
    PaginationResult,
    ITEMS_TYPE
)


class PaginationManager:
    """
    异步分页器。

    负责：

        - count
        - limit
        - offset
        - result


    不负责：

        - 查询条件
        - 排序
        - 权限
    """


    def __init__(
        self,
        session: AsyncSession,
    ):
        self.session = session

    async def _total(
        self,
        stmt: Select
    ) -> int:
        """
        总数量。
        """

        count_stmt = (
            select(
                func.count()
            )
            .select_from(
                stmt.subquery()
            )
        )


        result = await self.session.execute(
            count_stmt
        )

        return result.scalar_one()

    async def _items(
        self,
        stmt: Select,
        params: PaginationParams
    ) -> ITEMS_TYPE:
        items_stmt = (
            stmt
            .limit(
                params.limit
            )
            .offset(
                params.offset
            )
        )
        result = await self.session.execute(
            items_stmt
        )

        return list(
            result.scalars()
        )

    async def paginate(
        self,
        stmt: Select,
        params: PaginationParams
    ) -> PaginationResult:

        return PaginationResult(
            items=await self._items(
                stmt=stmt,
                params=params
            ),
            total=await self._total(
                stmt=stmt,
            ),
            page=params.page,
            size=params.size,
        )


if __name__ == "__main__":
    pass