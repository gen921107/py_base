#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: zset.py
# @created time: 2026-07-16 11:19:09 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from utils.infrastructure.redis.extensions.scripts.base import RedisScript


class ZAddRemByRankScript(RedisScript):

    """
    ZSet:

    zadd

    + 

    zremrangebyrank
    """


    @property
    def script(self):

        return """

        local name = KEYS[1]

        local start_num = ARGV[1]

        local stop_num = ARGV[2]


        local ret = redis.call(
            "zadd",
            name,
            unpack(ARGV,3)
        )


        redis.call(
            "zremrangebyrank",
            name,
            start_num,
            stop_num
        )


        return ret

        """



    async def __call__(
        self,
        name:str,
        mapping:dict,
        length:int,
    ):

        args=[
            0,
            -(length+1),
        ]


        for key,value in mapping.items():

            args.extend(
                [
                    value,
                    key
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