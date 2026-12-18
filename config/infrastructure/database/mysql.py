#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: database.py
# @created time: 2026-07-31 13:43:49 星期五
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from urllib.parse import quote_plus

from pydantic import Field

from config.base import BaseConfig


class MysqlConfig(BaseConfig):
    """
    Mysql配置
    """

    host: str = "127.0.0.1"

    port: int = 3306

    username: str = ""

    password: str = ""

    database: str = ""

    charset: str = "utf8mb4"

    driver_async: str = "aiomysql"

    driver_sync: str = "pymysql"

    pool_size: int = Field(
        default=20,
        ge=1,
    )

    pool_timeout: int = Field(
        default=30,
        gt=0
    )

    pool_recycle: int = 3600

    pool_pre_ping: bool = True

    max_overflow: int = Field(
        default=30,
        ge=0
    )

    def create_url(self, driver: str) -> str:
        return (
            f"mysql+{driver}://"
            f"{quote_plus(self.username)}:"
            f"{quote_plus(self.password)}@"
            f"{self.host}:{self.port}/"
            f"{self.database}"
            f"?charset={self.charset}"
        )

    @property
    def sync_url(self) -> str:
        return self.create_url(self.driver_sync)

    @property
    def async_url(self) -> str:
        return self.create_url(self.driver_async)


if __name__ == "__main__":
    pass