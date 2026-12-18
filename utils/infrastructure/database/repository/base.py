#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-07-25 16:38:28 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from typing import (
    Any,
    Generic,
    TypeVar,
    Sequence,
)

from sqlalchemy import (
    delete,
    exists,
    func,
    select,
    update,
    Select,
    Update,
    Delete
)

from utils.infrastructure.database.models.base import TModel

from utils.infrastructure.database.session import ExtendedAsyncSession

from utils.infrastructure.database.extensions.pagination import (
    PaginationParams,
    PaginationResult,
)


TStmt = TypeVar(
    "TStmt",
    Select,
    Update,
    Delete
)


class BaseRepository(
    Generic[TModel]
):
    """
    Repository 基类。

    负责：

        - CRUD
        - 查询
        - 分页


    不负责：

        - 软删除
        - 权限
        - 多租户
        - 缓存
        - 业务逻辑
    """


    def __init__(
        self,
        session: ExtendedAsyncSession,
        model: type[TModel],
    ) -> None:

        self.session = session
        self.model = model


    # ==========================================================
    # Hook
    # ==========================================================

    def _prepare_stmt(
        self,
        stmt: TStmt,
    ) -> TStmt:
        """
        Statement处理中间件。

        子类可重写：

            - SoftDelete
            - Tenant
            - Permission
            - DataScope

        默认不处理。
        """

        return stmt


    # ==========================================================
    # Statement Helper
    # ==========================================================

    def _apply_order_by(
        self,
        stmt: TStmt,
        order_by=None,
    ) -> TStmt:
        """
        添加排序。

        支持：

            User.created_at.desc()


        或：

            [
                User.created_at.desc(),
                User.id.desc()
            ]
        """

        if order_by is None:
            return stmt


        if not isinstance(
            order_by,
            (list, tuple)
        ):
            order_by = [
                order_by
            ]


        return stmt.order_by(
            *order_by
        )


    # ==========================================================
    # insert
    # ==========================================================
    async def insert(
        self,
        obj: TModel 
    ) -> TModel:
        self.session.add(obj)

        await self.session.flush()

        return obj


    # ==========================================================
    # insert all
    # ==========================================================
    async def insert_all(
        self,
        objs: Sequence[TModel],
    ) -> Sequence[TModel]:

        self.session.add_all(
            objs
        )

        await self.session.flush()

        return objs


    # ==========================================================
    # Query
    # ==========================================================
    def _query(
        self,
        *conditions,
        order_by=None,
    ) -> TStmt:
        """
        查询语句 构造stmt 不执行查询
        """
        stmt = select(self.model).where(*conditions)

        stmt = self._prepare_stmt(
            stmt
        )

        stmt = self._apply_order_by(
            stmt,
            order_by
        )
        
        return stmt

    async def get(
        self,
        *conditions,
        order_by=None,
    ) -> TModel | None:
        """
        查询单条数据。
        """
        stmt = self._query(
            *conditions,
            order_by=order_by
        )

        stmt = stmt.limit(1)

        result = await self.session.execute(
            stmt
        )

        return result.scalar_one_or_none()

    async def get_by_id(
        self,
        model_id: int,
    ) -> TModel | None:

        return await self.get(
            self.model.id == model_id
        )

    async def list(
        self,
        *conditions,
        order_by=None,
    ) -> list[TModel]:
        """
        查询列表。
        """

        stmt = self._query(
            *conditions,
            order_by=order_by
        )

        result = await self.session.execute(
            stmt
        )

        return list(
            result.scalars()
        )

    async def paginate(
        self,
        *conditions,
        params: PaginationParams | None = None,
        order_by=None,
    ) -> PaginationResult[TModel]:
        """
        分页查询。
        """

        if params is None:
            params = PaginationParams()

        stmt = self._query(
            *conditions,
            order_by=order_by
        )

        return await self.session.pagination.paginate(
            stmt=stmt,
            params=params
        )

    async def count(
        self,
        *conditions,
    ) -> int:
        """
        统计数量。
        """

        stmt = self._prepare_stmt(
            select(func.count())
            .select_from(self.model)
            .where(*conditions)
        )

        result = await self.session.execute(
            stmt
        )

        return result.scalar_one()

    async def exists(
        self,
        *conditions,
    ) -> bool:
        """
        判断是否存在。
        """

        stmt = self._prepare_stmt(
            select(
                exists().where(*conditions)
            )
        )

        result = await self.session.execute(
            stmt
        )

        return bool(
            result.scalar()
        )


    # ==========================================================
    # Update
    # ==========================================================
    async def update(
        self,
        values: dict[str, Any],
        *conditions,
    ) -> int:

        stmt = self._prepare_stmt(
            update(self.model)
            .where(*conditions)
            .values(**values)
        )

        result = await self.session.execute(
            stmt
        )

        return result.rowcount or 0


    async def update_by_id(
        self,
        id: int,
        values: dict[str, Any],
    ) -> bool:

        return await self.update(
            values,
            self.model.id == id,
        ) == 1


    # ==========================================================
    # Delete
    # ==========================================================

    async def delete(
        self,
        *conditions,
    ) -> int:

        stmt = self._prepare_stmt(
            delete(self.model)
            .where(*conditions)
        )

        result = await self.session.execute(
            stmt
        )

        return result.rowcount or 0

    async def delete_by_id(
        self,
        id: int,
    ) -> int:

        return await self.delete(
            self.model.id == id,
        )


if __name__ == "__main__":
    pass