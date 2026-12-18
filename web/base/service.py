#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-07-25 20:30:51 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from abc import ABC
from typing import TypeVar, Generic
from web.base.mapper import TMapper
from utils.infrastructure import Infrastructure, DatabaseManager
from web.base.repository import BaseRepository


class BaseService(
    ABC,
    Generic[TMapper]
):
    """
    Service 基类。

    提供业务层公共资源。
    """
    def __init__(
        self,
        mapper: TMapper,
        database: DatabaseManager = Infrastructure.database.main,
    ):
        self.mapper = mapper
        self.database = database



if __name__ == "__main__":
    pass