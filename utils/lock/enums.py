#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: enums.py
# @created time: 2026-07-26 21:37:18 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from enum import Enum


class LockState(str, Enum):
    """
    锁生命周期状态。
    """

    NEW = "new"

    ACQUIRED = "acquired"

    RELEASED = "released"


if __name__ == "__main__":
    pass