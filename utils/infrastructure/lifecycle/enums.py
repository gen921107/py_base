#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: enums.py
# @created time: 2026-07-26 11:30:05 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from enum import Enum
from enum import auto


class ResourceState(Enum):
    """
    资源生命周期状态。

    用于：

        Session
        Transaction
        Connection
        Channel
    """

    NEW = auto()

    ACTIVE = auto()

    CLOSED = auto()

    FAILED = auto()


class ManagerState(Enum):
    """
    基础设施管理器状态。

    用于：

        DatabaseManager
        RedisManager
        RabbitMQManager
    """

    NEW = auto()

    INITIALIZING = auto()

    ACTIVE  = auto()

    CLOSING = auto()

    CLOSED = auto()

    FAILED = auto()


if __name__ == "__main__":
    pass