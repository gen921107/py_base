#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: logging.py
# @created time: 2026-08-05 16:14:21 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from pydantic import Field

from config.base import BaseConfig
from config.logging.logger import LoggerConfig
from config.types.logging import LogLevel


class LoggingConfig(BaseConfig):
    """
    日志配置
    """
    logger: dict[str, LoggerConfig] = Field(
        default_factory=lambda: {
            "main": LoggerConfig(),

            "uvicorn": LoggerConfig(
                level=LogLevel.INFO
            ),

            "uvicorn.error": LoggerConfig(
                level=LogLevel.INFO
            ),

            "uvicorn.access": LoggerConfig(
                level=LogLevel.INFO
            ),
            "sqlalchemy.engine": LoggerConfig(
                level=LogLevel.WARNING
            )
        }
    )


if __name__ == "__main__":
    pass