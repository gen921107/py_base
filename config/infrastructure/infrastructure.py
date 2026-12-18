#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: database.py
# @created time: 2026-07-14 23:32:02 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from pydantic import Field

from config.base import BaseConfig

from config.infrastructure.database.database import (
    DatabaseConfig
)
from config.infrastructure.redis import RedisConfig
from config.infrastructure.rabbitmq import RabbitMQConfig


class InfrastructureConfig(BaseConfig):
    """
    数据基础设施配置
    """

    database: dict[str, DatabaseConfig] = Field(
        default_factory=lambda: {
            "main": DatabaseConfig()
        }
    )

    redis:  dict[str, RedisConfig] = Field(
        default_factory=lambda: {
            "main": RedisConfig()
        }
    )

    rabbitmq: dict[str, RabbitMQConfig] = Field(
        default_factory=lambda: {
            "main": RabbitMQConfig()
        }
    )



if __name__ == "__main__":
    pass