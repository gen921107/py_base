#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: hash.py
# @created time: 2026-07-16 10:56:39 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from utils.infrastructure.redis.extensions.scripts.base import RedisScript


class HSetExScript(RedisScript):

    """
    Hash:

    hset + expire
    """


    @property
    def script(self) -> str:
        return """
        local name = KEYS[1]

        local expire_time = ARGV[1]

        local key = ARGV[2]

        local value = ARGV[3]


        local ret = redis.call(
            "hset",
            name,
            key,
            value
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
        name: str,
        key: str,
        value: str,
        expire: int,
    ):

        return await self.execute(
            keys=[
                name
            ],
            args=[
                expire,
                key,
                value,
            ]
        )


class HMSetExScript(RedisScript):

    """
    Hash:

    hmset + expire
    """

    @property
    def script(self) -> str:
        return """

        local name = KEYS[1]

        local expire_time = ARGV[1]


        local ret = redis.call(
            "hmset",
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
        data:dict,
        expire:int,
    ):

        args=[
            expire
        ]


        for key,value in data.items():

            if value is None:
                continue


            args.extend(
                [
                    key,
                    value
                ]
            )


        return await self.execute(
            keys=[
                name
            ],
            args=args
        )

if __name__ == "__main__":
    pass