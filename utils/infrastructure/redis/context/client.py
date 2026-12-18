#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: client.py
# @created time: 2026-07-26 18:05:57 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from typing import cast

from utils.infrastructure.context import (
    ResourceContext,
)

from redis.exceptions import RedisError

from utils.exceptions.redis import RedisException
from utils.infrastructure.redis.client import (
    ExtendedRedisClient
)


class RedisClientContext(
    ResourceContext,
):
    """
    Redis客户端上下文。


    负责：

        获取 Redis Client

        生命周期管理


    不负责：

        Cache

        Key

        Script
    """


    def __init__(
        self,
        client: ExtendedRedisClient
    ) -> None:

        super().__init__()

        self._client: ExtendedRedisClient = client


    async def __aenter__(
        self,
    ) -> ExtendedRedisClient:

        self._activate()

        return cast(
            ExtendedRedisClient,
            self._client
        )

    async def __aexit__(
        self,
        exc_type,
        exc_val,
        exc_tb,
    ) -> None:
        self._close()
        if isinstance(exc_val, RedisError):
            raise RedisException(
                "redis operation failed"
            ) from exc_val


if __name__ == "__main__":
    pass