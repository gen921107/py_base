#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: rabbitmq.py
# @created time: 2026-07-14 22:01:13 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from urllib.parse import quote_plus

from config.base import BaseConfig


class RabbitMQConfig(BaseConfig):

    host: str = "127.0.0.1"

    port: int = 5672

    username: str = ""

    password: str = ""

    vhost: str = "/"

    heartbeat: int = 60

    connection_timeout: int = 30

    prefetch_count: int = 100

    @property
    def url(self) -> str:

        username = quote_plus(self.username)
        password = quote_plus(self.password)

        vhost = self.vhost

        if not vhost.startswith("/"):
            vhost = "/" + vhost
        return (
            f"amqp://"
            f"{username}:{password}@"
            f"{self.host}:{self.port}"
            f"{vhost}"
        )


if __name__ == "__main__":
    pass