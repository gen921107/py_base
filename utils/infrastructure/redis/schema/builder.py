#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: builder.py
# @created time: 2026-07-15 21:05:52 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations


from config import config

from .types import RedisDataType



class RedisKeyBuilder:
    """
    Redis名称生成器。

    统一管理：

    - key
    - channel
    - lock
    - cache

    """

    separator = ":"


    @classmethod
    def build(
        cls,
        data_type: RedisDataType,
        *parts: str | int
    ) -> str:
        """
        生成Redis名称。


        示例:

        build(
            RedisDataType.HASH,
            "user",
            "info",
            100
        )


        返回:

        pf:hash:user:info:100

        """

        prefix = (
            config()
            .database
            .redis
            .prefix
        )


        items = [

            prefix.rstrip(":"),

            data_type.value

        ]


        items.extend(

            str(item).strip(":")

            for item in parts

        )


        return cls.separator.join(items)


if __name__ == "__main__":
    pass