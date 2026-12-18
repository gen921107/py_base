#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: list.py
# @created time: 2026-07-16 11:16:47 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from utils.infrastructure.redis.extensions.scripts.base import RedisScript


class LPushExScript(RedisScript):
    """
    List:

    lpush + expire
    """


    @property
    def script(self):

        return """

        local name = KEYS[1]

        local expire_time = ARGV[1]

        local unpack = unpack or table.unpack


        local ret = redis.call(
            "lpush",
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
                *values
            ]
        )


class RPushExScript(RedisScript):
    """
    List:

    rpush + expire
    """


    @property
    def script(self):

        return """

        local name = KEYS[1]

        local expire_time = ARGV[1]

        local unpack = unpack or table.unpack


        local ret = redis.call(
            "rpush",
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
                *values
            ]
        )


class LPushTrimScript(RedisScript):
    """
    List:

    lpush + ltrim

    控制队列长度
    """


    @property
    def script(self):

        return """

        local name = KEYS[1]

        local start_num = ARGV[1]

        local stop_num = ARGV[2]


        local unpack = unpack or table.unpack


        local ret = redis.call(
            "lpush",
            name,
            unpack(ARGV,3)
        )


        if ret > tonumber(stop_num)+1
        then

            redis.call(
                "ltrim",
                name,
                start_num,
                stop_num
            )

        end


        return ret

        """



    async def __call__(
        self,
        name:str,
        values:list,
        length:int,
    ):

        return await self.execute(
            keys=[
                name
            ],
            args=[
                0,
                length-1,
                *values,
            ]
        )
        
if __name__ == "__main__":
    pass