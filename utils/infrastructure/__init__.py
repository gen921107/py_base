#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: __init__.py
# @created time: 2026-07-27 20:01:44 星期一
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from utils.infrastructure.factory import InfrastructureFactory
from utils.infrastructure.database.manager import DatabaseManager
from utils.infrastructure.redis.manager import RedisManager
from utils.infrastructure.rabbitmq.manager import RabbitMQManager


class Infrastructure:
    global factory
    factory = InfrastructureFactory.instance()
    factory.startup()
    class database:
        main: DatabaseManager = factory.database.get("main")
    class redis:
        main: RedisManager = factory.redis.get("main")
    class rabbitmq:
        main: RabbitMQManager = factory.rabbitmq.get("main")

    @classmethod
    def health(cls):
        return factory.health()


__all__ = [
    Infrastructure,
]


if __name__ == "__main__":
    pass