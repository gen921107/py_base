#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: memory.py
# @created time: 2026-07-26 18:50:49 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from typing import Any

from utils.cache.backends.backend import (
    CacheBackend,
)


class MemoryCacheBackend(
    CacheBackend,
):
    """
    内存缓存。


    用于：

        测试

        单元环境
    """

    def __init__(
        self,
    ) -> None:

        self._data: dict[str, Any] = {}

    @property
    def client(
        self,
    ) -> dict[str, Any]:

        return self._data


if __name__ == "__main__":
    cache = MemoryCacheBackend()
    client = cache.client
    client.get("")