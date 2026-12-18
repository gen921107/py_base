#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: redis.py
# @created time: 2026-07-26 21:40:27 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

import uuid

from utils.lock.base import BaseLock

from utils.infrastructure.redis.context import (
    RedisClientContext,
)


class RedisLock(BaseLock):
    """
    基于 Redis 的分布式锁。

    负责：

        获取锁

        释放锁

        续期锁

    不负责：

        Redis Client 生命周期

        Lua Script 管理
    """

    def __init__(
        self,
        context: RedisClientContext,
        key: str,
        expire: int,
    ) -> None:

        super().__init__()

        self._context = context

        self._key = key

        self._expire = expire

        self._token = str(
            uuid.uuid4()
        )

    @property
    def key(self) -> str:
        return self._key

    @property
    def token(self) -> str:
        return self._token

    @property
    def expire(self) -> int:
        return self._expire

    async def acquire(
        self,
    ) -> bool:
        """
        获取锁。
        """
        async with self._context as client:
            success = await client.set(
                self._key,
                self._token,
                nx=True,
                ex=self._expire,
            )

            if success:
                self._acquired()

            return bool(success)

    async def release(
        self,
    ) -> bool:
        """
        释放锁。
        """

        if not self.acquired:
            return False

        async with self._context as client:
            success = await client.scripts.release_lock(
                self._key,
                self._token,
            )

            if success:
                self._released()

            return bool(success)

    async def renew(
        self,
        expire: int | None = None,
    ) -> bool:
        """
        续期锁。
        """

        if not self.acquired:
            return False

        async with self._context as client:
            ttl = expire or self._expire
            success = await client.scripts.renew_lock(
                self._key,
                self._token,
                ttl,
            )

            if success:
                self._expire = ttl

            return bool(success)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"key={self._key!r}, "
            f"expire={self._expire}, "
            f"state={self.state.value!r}"
            f")"
        )

if __name__ == "__main__":
    pass