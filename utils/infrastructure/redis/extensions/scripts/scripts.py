#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: scripts.py
# @created time: 2026-07-16 11:00:16 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from redis.asyncio import Redis
from redis.asyncio.cluster import RedisCluster

from utils.infrastructure.redis.extensions.scripts.hash import (
    HSetExScript,
    HMSetExScript,
)

from utils.infrastructure.redis.extensions.scripts.list import (
    LPushExScript,
    RPushExScript,
    LPushTrimScript,
)

from utils.infrastructure.redis.extensions.scripts.set import (
    SAddExScript,
    SPopRemScript,
)

from utils.infrastructure.redis.extensions.scripts.zset import (
    ZAddRemByRankScript,
)

from utils.infrastructure.redis.extensions.scripts.lock import (
    ReleaseLockScript,
    RenewLockScript
)

from utils.infrastructure.redis.types import RedisClient


class RedisScripts:
    """
    Redis Lua Script管理器。

    对外提供项目扩展Redis能力。
    """


    def __init__(
        self,
        client: RedisClient
    ):
        self.client = client

        self.hsetex = HSetExScript(
            client
        )


        self.hmsetex = HMSetExScript(
            client
        )


        self.lpushex = LPushExScript(
            client
        )


        self.rpushex = RPushExScript(
            client
        )


        self.lpushtrim = LPushTrimScript(
            client
        )


        self.saddex = SAddExScript(
            client
        )


        self.spoprem = SPopRemScript(
            client
        )


        self.zaddrembyrank = ZAddRemByRankScript(
            client
        )

        self.release_lock = ReleaseLockScript(
            client
        )   

        self.renew_lock = RenewLockScript(
            client
        )   


if __name__ == "__main__":
    pass