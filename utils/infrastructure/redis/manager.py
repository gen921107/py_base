#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: redis.py
# @created time: 2026-07-15 19:13:06 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations


from typing import cast

from config.infrastructure.redis import RedisConfig

from config.types.redis import (
    RedisMode,
)


from utils.logging import Logging
from utils.infrastructure.base import (
    InfrastructureManager,
)


from utils.infrastructure.redis.client import (
    ExtendedRedis,
    ExtendedRedisCluster,
    ExtendedRedisClient,
)

from utils.infrastructure.redis.context.client import (
    RedisClientContext
)


class RedisManager(
    InfrastructureManager,
):
    """
    Redis基础设施管理器。


    负责：

        Redis Client生命周期


    不负责：

        Cache业务

        Key管理

        Lua Script

        Lock业务
    """

    def __init__(
        self,
        config: RedisConfig
    ):
        super().__init__()

        self._config = config
        self._client: ExtendedRedisClient | None = None

    # ==================================================
    # Config
    # ==================================================

    # ==================================================
    # Create Resources
    # ==================================================

    def _create_resources(
        self
    ) -> None:
        """
        创建Redis Client。
        """
        if self._config.mode == RedisMode.CLUSTER:

            self._client = (
                self._create_client(
                    self._config,
                    ExtendedRedisCluster
                )
            )

        else:

            self._client = (
                self._create_client(
                    self._config,
                    ExtendedRedis
                )
            )

    # ==================================================
    # Client Factory
    # ==================================================

    @staticmethod
    def _create_client(
        cfg: RedisConfig,
        client_class: type[ExtendedRedisClient]
    ) -> ExtendedRedisClient:

        return client_class(

            host=cfg.host,

            port=cfg.port,

            db=cfg.db,

            username=cfg.username,

            password=cfg.password,

            max_connections=(
                cfg.max_connections
            ),

            socket_timeout=(
                cfg.socket_timeout
            ),

            socket_connect_timeout=(
                cfg.socket_connect_timeout
            ),

            decode_responses=(
                cfg.decode_responses
            ),

            retry_on_timeout=(
                cfg.retry_on_timeout
            ),
        )

    # ==================================================
    # Context
    # ==================================================

    def context(
        self
    ) -> RedisClientContext:

        self._ensure_ready()

        return RedisClientContext(
            cast(
                ExtendedRedisClient,
                self._client
            )
        )

    # ==================================================
    # Release Resources
    # ==================================================

    async def _release_resources(
        self
    ) -> None:

        if self._client is not None:
            await self._client.aclose()

    # ==================================================
    # Clear Resources
    # ==================================================

    def _clear_resources(
        self
    ) -> None:

        self._client = None

    # ==================================================
    # Health
    # ==================================================

    async def health(
        self
    ) -> bool:
        try:
            async with self.context() as client:
                return await client.ping()

        except Exception as e:
            Logging.main.exception(
                "redis health failed: %s" % e,
            )
            return False


if __name__ == "__main__":
    pass