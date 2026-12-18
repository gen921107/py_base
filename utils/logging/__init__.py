#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: __init__.py
# @created time: 2026-07-27 20:40:04 星期一
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from config import config

from logging import Logger

from utils.logging.manager import LoggerManager


logger_manager = LoggerManager(config().logging)


class Logging:
    main: Logger = logger_manager.logger("main")

__all__ = [
    Logging,
]


if __name__ == "__main__":
    pass