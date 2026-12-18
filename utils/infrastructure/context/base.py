#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-07-26 11:33:13 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from abc import ABC, abstractmethod

from utils.infrastructure.lifecycle import (
    ResourceState,
    ResourceLifecycleMixin,
)


class ResourceContext(
    ABC,
    ResourceLifecycleMixin,
):
    """
    负责：

    提供 Redis Client 访问上下文

    Context 生命周期管理


    不负责：

    Redis Client 创建

    Redis Client 释放

    Cache

    Key

    Script

    """


    def __init__(
        self,
    ) -> None:
        super().__init__()

    def _activate(
        self,
    ) -> None:

        if not self.is_new:

            raise RuntimeError(
                f"Invalid state transition: "
                f"{self._state} -> ACTIVE"
            )


        self._set_state(
            ResourceState.ACTIVE
        )

    def _close(
        self,
    ) -> None:

        if not self.is_active:
            return

        self._set_state(
            ResourceState.CLOSED
        )

    @abstractmethod
    async def __aenter__(self):
        raise NotImplementedError

    @abstractmethod
    async def __aexit__(self, exc_type, exc, tb):
        raise NotImplementedError


if __name__ == "__main__":
    pass