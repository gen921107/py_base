#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: redis.py
# @created time: 2026-07-14 22:29:46 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from enum import StrEnum


class RedisMode(StrEnum):

    SINGLE = "single"

    CLUSTER = "cluster"

    SENTINEL = "sentinel"


if __name__ == "__main__":
    pass