#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: console.py
# @created time: 2026-08-05 16:18:04 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from config.base import BaseConfig
from config.types.logging import LogLevel

# 日志
DEFAULT_LOG_LEVEL = LogLevel.DEBUG


class ConsoleConfig(BaseConfig):
    enable: bool = True
    level: LogLevel = DEFAULT_LOG_LEVEL


if __name__ == "__main__":
    pass