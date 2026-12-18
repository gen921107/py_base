#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: types.py
# @created time: 2026-07-26 20:28:25 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from redis.asyncio import Redis
from redis.asyncio.cluster import RedisCluster


RedisClient = Redis | RedisCluster


if __name__ == "__main__":
    pass