#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: logging.py
# @created time: 2026-07-14 22:29:13 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from enum import StrEnum


class LogLevel(StrEnum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class FmtType(StrEnum):
    """
    日志格式类型。
    """
    TEXT = "text"
    JSON = "json"


if __name__ == "__main__":
    pass