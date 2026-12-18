#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: context.py
# @created time: 2026-07-15 12:55:17 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

# -*- coding: utf-8 -*-

"""
数据库会话上下文。

职责：
    - 管理 Session 生命周期
    - 自动Commit/Rollback
    - 自动关闭 Session
    - 为 Database 提供统一的上下文接口

设计说明：
    Context 仅负责 Session 生命周期，
    不负责：

        - Engine 创建
        - SessionFactory 创建

    SessionFactory 由 Database 管理器维护，
    Context 仅负责调用 SessionFactory 创建 Session。

推荐使用：

    async with Database.session() as session:
        ...

    - NestedTransactionContext
"""

from __future__ import annotations

from typing import cast

from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
)
from sqlalchemy.exc import SQLAlchemyError
from utils.exceptions.database import DatabaseException


from utils.infrastructure.context import (
    ResourceContext,
)
from utils.infrastructure.database.session import ExtendedAsyncSession


class SessionContext(
    ResourceContext
):

    """
    数据库事务上下文。

    负责：

        - 创建 Session
        - 管理事务生命周期
        - commit
        - rollback
        - close Session

    不负责：

        - Repository
        - 业务逻辑
        - SQL
    """
    def __init__(
        self,
        session_factory: async_sessionmaker[ExtendedAsyncSession],
        read_only: bool = False
    ) -> None:

        super().__init__()

        self._session_factory = (
            session_factory
        )
        self._session: ExtendedAsyncSession | None = None
        self.read_only = read_only

    async def __aenter__(
        self,
    ) -> ExtendedAsyncSession:
        if self.is_active:
            raise RuntimeError(
                "SessionContext already active"
            )

        try:
            self._session = (
                self._session_factory()
            )
        except SQLAlchemyError as exc:
            raise DatabaseException(
                "create database session failed"
            ) from exc

        self._activate()
        return cast(
            ExtendedAsyncSession,
            self._session
        )


    async def __aexit__(
        self,
        exc_type,
        exc_val,
        exc_tb,
    ) -> bool | None:

        if self._session is None:
            return

        error = exc_val
        cause = None

        try:
            if exc_type is not None:
                if isinstance(exc_val, SQLAlchemyError):
                    error = DatabaseException(
                        "database operation failed"
                    )
                    cause = exc_val

                await self._session.rollback()

            elif not self.read_only:
                try:
                    await self._session.commit()
                except SQLAlchemyError:
                    # 提交异常，尝试回滚
                    await self._session.rollback()
                    raise
            else:
                await self._session.rollback()

        except SQLAlchemyError as exc:
            if error is None:
                error = DatabaseException(
                    "database transaction failed"
                )
                cause = exc

        finally:
            try:
                await self._session.close()

            except SQLAlchemyError as exc:
                if error is None:
                    error = DatabaseException(
                        "database session close failed"
                    )
                    cause = exc

            finally:
                self._session = None
                self._close()

        if error is not None:
            if error is exc_val:
                return False

            raise error from cause


if __name__ == "__main__":
    pass