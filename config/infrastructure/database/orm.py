#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: orm.py
# @created time: 2026-07-14 22:56:02 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from config.base import BaseConfig


class ORMConfig(BaseConfig):

    echo: bool = False

    expire_on_commit: bool = False

    autoflush: bool = False

    future: bool = True

    pool_pre_ping: bool = True


if __name__ == "__main__":
    pass