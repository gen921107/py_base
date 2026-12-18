#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: types.py
# @created time: 2026-07-15 21:04:55 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from enum import Enum


class RedisDataType(str, Enum):
    """
    Redis数据类型。

    用于生成key名称。

    """

    STRING = "string"

    HASH = "hash"

    LIST = "list"

    SET = "set"

    ZSET = "zset"

    CHANNEL = "channel"

    LOCK = "lock"

    CACHE = "cache"


if __name__ == "__main__":
    pass