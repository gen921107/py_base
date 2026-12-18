#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: redis.py
# @created time: 2026-07-14 21:59:00 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from pydantic import Field
from urllib.parse import quote_plus

from config.base import BaseConfig
from config.types.redis import RedisMode
from common.conts import HOUR, SECOND


class RedisConfig(BaseConfig):

    prefix: str = ""

    mode: str = RedisMode.SINGLE
    # 节点, 集群模式配置
    node: list[str] = Field(
        default_factory=list,
        description="redis节点, 集群模式配置"
    )

    host: str = "127.0.0.1"

    port: int = 6379

    username: str = ""

    password: str = ""

    db: int = Field(
        default=0,
        ge=0,
        le=15
    )

    decode_responses: bool = True

    socket_timeout: int = 5

    socket_connect_timeout: int = 5

    retry_on_timeout: bool = True

    max_connections: int = 50

    health_check_interval: int = SECOND.seconds * 30

    default_expire: int = HOUR.seconds * 24

    lock_expire: int = SECOND.seconds * 30

    @property
    def url(self) -> str:
        if self.password:
            password = quote_plus(self.password)
            return(
                f"redis://:{password}@"
                f"{self.host}:{self.port}/{self.db}"
            )
        return f"redis://{self.host}:{self.port}/{self.db}"


if __name__ == "__main__":
    pass