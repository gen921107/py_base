#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: database.py
# @created time: 2026-07-14 18:57:39 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc


"""
数据库连接管理器。

职责：

    - 管理异步 Engine
    - 管理异步 SessionFactory
    - 管理数据库连接生命周期

设计说明：

    Database 采用单例方式管理数据库连接资源，
    整个项目仅维护一组 Engine。

    Session 并不是单例。

    每次调用 context() 都会创建新的
    Session，并通过 Context 自动释放。

生命周期：

    _create_resources()
        ↓
    engine()
    session_factory()
        ↓
    _release_resources()

推荐使用：

    with Database.context() as session:
        ...

"""

from __future__ import annotations

from typing import cast

from sqlalchemy import text


from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    async_sessionmaker,
    create_async_engine,
)


from config.infrastructure.infrastructure import DatabaseConfig
from utils.logging import Logging


from utils.infrastructure.base import (
    InfrastructureManager,
)

from utils.infrastructure.database.session import (
    ExtendedAsyncSession
)

from utils.infrastructure.database.context import (
    SessionContext,
)


class DatabaseManager(
    InfrastructureManager,
):
    """
    数据库基础设施管理器。


    管理：

        Engine

        SessionFactory


    不负责：

        ORM Model

        Repository

        业务事务
    """




    def __init__(
        self,
        config: DatabaseConfig
    ):
        super().__init__()

        self._config = config
        self._engine: AsyncEngine | None = None
        self._session_factory: (
            async_sessionmaker[ExtendedAsyncSession]
            | None
        ) = None

    @property
    def config(self) -> DatabaseConfig:
        return self._config

    # ==================================================
    # Create Resources
    # ==================================================

    def _create_resources(
        self,
    ) -> None:
        """
        创建数据库资源。
        """
        self._engine = (
            self._create_engine()
        )

        self._session_factory = (
            self._create_session_factory()
        )

    def _create_engine(
        self,
    ) -> AsyncEngine:

        mysql = self._config.mysql
        orm = self._config.orm

        return create_async_engine(

            mysql.async_url,

            echo=orm.echo,

            pool_size=mysql.pool_size,

            pool_timeout=mysql.pool_timeout,

            pool_recycle=mysql.pool_recycle,

            pool_pre_ping=mysql.pool_pre_ping,

            max_overflow=mysql.max_overflow,
        )

    def _create_session_factory(
        self
    ) -> async_sessionmaker[ExtendedAsyncSession]:

        if self._engine is None:
            raise RuntimeError(
                "engine not initialized"
            )

        orm = self._config.orm

        return async_sessionmaker(

            bind=self._engine,

            class_=ExtendedAsyncSession,

            expire_on_commit=(
                orm.expire_on_commit
            ),

            autoflush=(
                orm.autoflush
            ),
        )

    # ==================================================
    # Release Resources
    # ==================================================

    async def _release_resources(
        self,
    ) -> None:
        """
        释放数据库资源。
        """

        if self._engine:
            await self._engine.dispose()

    # ==================================================
    # Clear Resources
    # ==================================================

    def _clear_resources(
        self
    ) -> None:

        self._engine = None
        self._session_factory = None

    # ==================================================
    # Factory
    # ==================================================

    def context(
        self,
        read_only: bool = False
    ) -> SessionContext:
        self._ensure_ready()

        return SessionContext(
            cast(
                async_sessionmaker[ExtendedAsyncSession],
                self._session_factory,
                read_only=read_only
            )
        )

    # ==================================================
    # Health
    # ==================================================

    async def health(
        self,
    ) -> bool:

        try:
            async with self.context() as conn:
                result = await conn.execute(
                    text("SELECT 1")
                )
                return result.scalar_one() == 1

        except Exception as e:
            Logging.main.exception(
                "database health failed: %s" % e,
            )

            return False


if __name__ == "__main__":
    pass