#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-07-26 21:38:51 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from utils.lock.enums import LockState
from utils.exceptions.lock import LockAcquireError


class BaseLock(ABC):
    """
    分布式锁基类。
    """

    def __init__(self) -> None:

        self._state = LockState.NEW

    @property
    def state(self) -> LockState:

        return self._state

    @property
    def acquired(self) -> bool:

        return self._state is LockState.ACQUIRED

    @property
    def released(self) -> bool:

        return self._state is LockState.RELEASED

    def _acquired(self) -> None:

        self._state = LockState.ACQUIRED

    def _released(self) -> None:

        self._state = LockState.RELEASED

    @abstractmethod
    async def acquire(self) -> bool:
        ...

    @abstractmethod
    async def release(self) -> bool:
        ...

    async def renew(
        self,
        expire: int | None = None,
    ) -> bool:
        """
        默认不支持续期。
        """
        return False

    async def __aenter__(self):

        ok = await self.acquire()

        if not ok:
            raise LockAcquireError(
                "Acquire lock failed",
                detail={
                    "state": self.state
                }
            )

        return self

    async def __aexit__(
        self,
        exc_type,
        exc_val,
        exc_tb,
    ) -> None:

        await self.release()


if __name__ == "__main__":
    pass