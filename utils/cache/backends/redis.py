#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: redis.py
# @created time: 2026-07-26 18:49:13 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations



from utils.cache.backends.backend import (
    CacheBackend,
)
from utils.infrastructure.redis import ExtendedRedisClient
from utils.infrastructure.redis.context import RedisClientContext


class RedisCacheBackend(
    CacheBackend,
):
    """
    Redis Cache Backend。


    负责：

        Redis客户端封装


    不负责：

        Redis连接创建
    """


    def __init__(
        self,
        context: RedisClientContext 
    ) -> None:

        self._context = context



    @property
    def client(
        self,
    ) -> RedisClientContext:

        return self._context


if __name__ == "__main__":
    pass