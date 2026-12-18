#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-07-16 10:51:08 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from abc import ABC, abstractmethod

from utils.infrastructure.redis.types import (
    RedisClient,
)


class RedisScript(ABC):
    """
    Redis Lua Script 基类。
    """

    _SCRIPT_CACHE: str | None = None


    def __init__(
        self,
        client: RedisClient,
    ) -> None:

        self.client = client

        self._sha: str | None = None


    @property
    @abstractmethod
    def script(
        self,
    ) -> str:
        raise NotImplementedError


    @classmethod
    def _get_script(
        cls,
        instance: RedisScript,
    ) -> str:

        if cls._SCRIPT_CACHE is None:

            cls._SCRIPT_CACHE = (
                instance.script
            )

        return cls._SCRIPT_CACHE


    async def _load(
        self,
    ) -> str:

        if self._sha is None:

            self._sha = await self.client.script_load(
                self._get_script(self)
            )

        return self._sha


    async def execute(
        self,
        keys: list[str] | None = None,
        args: list | None = None,
        retry: bool = False,
    ):

        sha = await self._load()

        try:

            return await self.client.evalsha(
                sha,
                len(keys or []),
                *(keys or []),
                *(args or []),
            )

        except Exception as e:

            if (
                retry
                or "NOSCRIPT" not in str(e)
            ):
                raise


            self._sha = None


            sha = await self._load()


            return await self.client.evalsha(
                sha,
                len(keys or []),
                *(keys or []),
                *(args or []),
            )

if __name__ == "__main__":
    pass