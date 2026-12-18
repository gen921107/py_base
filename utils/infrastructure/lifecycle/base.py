#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: resource.py
# @created time: 2026-07-26 15:54:14 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations
from abc import ABC, abstractmethod
from utils.infrastructure.lifecycle.enums import (
    ResourceState,
    ManagerState
)

LifecycleState = ResourceState | ManagerState


class LifecycleMixin:
    """
    资源生命周期管理。

    Context类使用。
    """

    def __init__(
        self,
        lifecycle_state: type[LifecycleState]
    ) -> None:

        self._state: LifecycleState = (
            lifecycle_state.NEW
        )
        self._lifecycle_state: type[LifecycleState] = (
            lifecycle_state
        )

    @property
    def state(
        self,
    ) -> LifecycleState:
        return self._state

    def _set_state(
        self,
        state: LifecycleState,
    ) -> None:

        self._state = state

    @property
    def is_new(
        self,
    ) -> bool:

        return (
            self._state
            is self._lifecycle_state.NEW
        )

    @property
    def is_active(
        self,
    ) -> bool:

        return (
            self._state
            is self._lifecycle_state.ACTIVE
        )

    @property
    def is_closed(
        self,
    ) -> bool:

        return (
            self._state
            is self._lifecycle_state.CLOSED
        )


if __name__ == "__main__":
    pass