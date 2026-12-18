#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: repository.py
# @created time: 2026-08-04 11:47:36 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from utils.logging import Logging
from utils.security import Security
from utils.infrastructure import Infrastructure
from utils.infrastructure.database.repository.soft_delete import (
    TModel,
    SoftDeleteRepository
)
from utils.infrastructure.database.session import ExtendedAsyncSession


class BaseRepository(
    SoftDeleteRepository[TModel],
):
    """
    Repository 基类。

    负责：

    Model ↔ Domain转换

    数据库访问

    Session生命周期

    基础CRUD
    """

    logger = Logging.main

    redis = Infrastructure.redis.main

    rabbitmq = Infrastructure.rabbitmq.main

    sensitive = Security.fernet


if __name__ == "__main__":
    pass