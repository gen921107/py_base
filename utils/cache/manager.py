#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: manager.py
# @created time: 2026-07-26 18:35:42 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from utils.cache.backends.backend import (
    CacheBackend,
)


class CacheManager:
    """
    Cache统一管理入口。


    负责：

        Backend注册

        Backend获取


    不负责：

        Cache操作
    """


    _backend: CacheBackend | None = None


    @classmethod
    def register(
        cls,
        backend: CacheBackend,
    ) -> None:
        """
        注册Cache Backend。
        """

        cls._backend = backend


    @classmethod
    def backend(
        cls,
    ) -> CacheBackend:
        """
        获取当前Backend。
        """

        if cls._backend is None:
            raise RuntimeError(
                "Cache backend not initialized"
            )

        return cls._backend


if __name__ == "__main__":
    pass