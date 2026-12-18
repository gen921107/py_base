#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: logger.py
# @created time: 2026-08-05 16:14:47 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from pydantic import Field
from config.base import BaseConfig
from config.types.logging import LogLevel
from config.logging.formatter import FormatterConfig
from config.logging.handler.console import ConsoleConfig
from config.logging.handler.file import FileConfig


# 日志
DEFAULT_LOG_LEVEL = LogLevel.DEBUG


class LoggerConfig(BaseConfig):
    level: LogLevel = DEFAULT_LOG_LEVEL

    formatter: FormatterConfig = Field(
        default_factory=FormatterConfig
    )
    console: ConsoleConfig = Field(
        default_factory=ConsoleConfig
    )
    file: FileConfig = Field(
        default_factory=FileConfig
    )


if __name__ == "__main__":
    pass