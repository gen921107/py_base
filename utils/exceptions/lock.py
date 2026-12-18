#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: lock.py
# @created time: 2026-07-31 11:07:23 星期五
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from utils.exceptions.base import InternalException


class LockError(InternalException):
    """
    Lock 基础异常。
    """


class LockAcquireError(LockError):
    """
    获取锁失败。
    """


class LockReleaseError(LockError):
    """
    释放锁失败。
    """


if __name__ == "__main__":
    pass