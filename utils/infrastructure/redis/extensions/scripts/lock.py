#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: lock.py
# @created time: 2026-07-16 12:13:52 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from utils.infrastructure.redis.extensions.scripts.base import RedisScript


class ReleaseLockScript(RedisScript):

    """
    删除分布式锁。

    只有token匹配才删除。
    """


    @property
    def script(self):

        return """

        local token = redis.call(
            "get",
            KEYS[1]
        )


        if token == ARGV[1]
        then

            return redis.call(
                "del",
                KEYS[1]
            )

        end


        return 0

        """



    async def __call__(
        self,
        key:str,
        token:str,
    ):

        return await self.execute(
            keys=[
                key
            ],
            args=[
                token
            ]
        )

class RenewLockScript(RedisScript):


    @property
    def script(self):

        return """

        local token = redis.call(
            "get",
            KEYS[1]
        )


        if token == ARGV[1]
        then

            return redis.call(
                "expire",
                KEYS[1],
                ARGV[2]
            )

        end


        return 0

        """


    async def __call__(
        self,
        key:str,
        token:str,
        expire:int,
    ):

        return await self.execute(
            keys=[
                key
            ],
            args=[
                token,
                expire
            ]
        )


if __name__ == "__main__":
    pass