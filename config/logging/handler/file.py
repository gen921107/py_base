#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: file.py
# @created time: 2026-08-05 16:17:13 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from config.base import BaseConfig
from config.types.logging import LogLevel
from common.conts import MB, UTF8

# 日志
DEFAULT_LOG_FILENAME = "logs/app.log"


class FileConfig(BaseConfig):
    enable: bool = False
    level: LogLevel = LogLevel.INFO
    filename: str = DEFAULT_LOG_FILENAME
    max_bytes: int = 10 * MB  # 10MB
    backup_count: int = 5
    encoding: str = UTF8


if __name__ == "__main__":
    pass