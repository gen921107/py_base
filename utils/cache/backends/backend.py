#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: backend.py
# @created time: 2026-07-26 18:47:39 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from typing import Any, Union
from abc import ABC, abstractmethod
from utils.infrastructure.redis import ExtendedRedisClient


class CacheBackend(
    ABC,
):
    """
    Cache 后端基类。


    不定义具体操作。


    不限制：

        Redis

        Memory

        Memcached
    """

    @abstractmethod
    @property
    def client(self) -> Union[
        dict[str, Any],
        ExtendedRedisClient
    ]:
        raise NotImplementedError


if __name__ == "__main__":
    pass