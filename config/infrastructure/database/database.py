#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: database.py
# @created time: 2026-07-31 13:43:49 星期五
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc


from pydantic import Field

from config.base import BaseConfig
from config.infrastructure.database.mysql import MysqlConfig
from config.infrastructure.database.orm import ORMConfig


class DatabaseConfig(BaseConfig):
    """
    database配置
    """
    mysql: MysqlConfig = Field(
        default_factory=MysqlConfig
    )
    orm: ORMConfig = Field(
        default_factory=ORMConfig
    )




if __name__ == "__main__":
    pass