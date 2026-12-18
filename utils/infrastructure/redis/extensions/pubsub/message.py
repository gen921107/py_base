#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: message.py
# @created time: 2026-07-15 20:40:35 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

"""
统一channel message格式
{
    "event":"task.created",
    "data":{
        "id":100
    },
    "timestamp":1750000000
}
"""

from __future__ import annotations


from datetime import datetime

from dataclasses import dataclass, asdict

import json



@dataclass
class RedisMessage:
    """
    Redis Pub/Sub消息结构。
    """

    event:str

    data:dict


    timestamp:int = None


    def __post_init__(self):

        if self.timestamp is None:

            self.timestamp = int(
                datetime.now().timestamp()
            )



    def dumps(self):

        return json.dumps(
            asdict(self),
            ensure_ascii=False
        )



    @classmethod
    def loads(
        cls,
        value:str
    ):

        return cls(
            **json.loads(value)
        )


if __name__ == "__main__":
    pass