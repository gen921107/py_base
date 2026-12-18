#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: set.py
# @created time: 2026-07-16 11:18:27 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from utils.infrastructure.redis.extensions.scripts.base import RedisScript


class SAddExScript(RedisScript):

    """
    Set:

    sadd + expire
    """


    @property
    def script(self):

        return """

        local name = KEYS[1]

        local expire_time = ARGV[1]


        local ret = redis.call(
            "sadd",
            name,
            unpack(ARGV,2)
        )


        redis.call(
            "expire",
            name,
            expire_time
        )


        return ret

        """



    async def __call__(
        self,
        name:str,
        values:list,
        expire:int,
    ):

        return await self.execute(
            keys=[
                name
            ],
            args=[
                expire,
                *values,
            ]
        )


class SPopRemScript(RedisScript):

    """
    随机获取并删除集合元素。
    """


    @property
    def script(self):

        return """

        local name = KEYS[1]

        local num = ARGV[1]


        local ret = redis.call(
            "srandmember",
            name,
            num
        )


        if next(ret) ~= nil
        then

            redis.call(
                "srem",
                name,
                unpack(ret)
            )

        end


        return ret

        """



    async def __call__(
        self,
        name:str,
        num:int=1,
    ):

        return await self.execute(
            keys=[
                name
            ],
            args=[
                num
            ]
        )


if __name__ == "__main__":
    pass