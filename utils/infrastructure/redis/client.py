#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: client.py
# @created time: 2026-07-26 20:11:14 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations


from redis.asyncio import Redis
from redis.asyncio.cluster import RedisCluster


from utils.infrastructure.redis.extensions import (
    ScriptsCommandMixin,
    PubSubCommandMixin
)


class RedisClientMixin(
    ScriptsCommandMixin,
    PubSubCommandMixin
):
    """
    Redis 客户端扩展入口。

    负责组合所有 Redis 扩展能力。

    后续可增加：

        PubSub

        Pipeline

        Lock

    """


class ExtendedRedis(
    RedisClientMixin,
    Redis,
):
    """
    扩展单节点 Redis 客户端。

    保留：

        Redis 原生命令。


    增加：

        scripts
    """



class ExtendedRedisCluster(
    RedisClientMixin,
    RedisCluster,
):
    """
    扩展 Redis Cluster 客户端。

    保留：

        Redis Cluster 原生命令。


    增加：

        scripts
    """


ExtendedRedisClient = (
    ExtendedRedis |
    ExtendedRedisCluster
)


if __name__ == "__main__":
    pass