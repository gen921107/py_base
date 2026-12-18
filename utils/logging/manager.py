#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: logger.py
# @created time: 2026-07-15 15:25:04 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

"""
日志管理器。
"""

from __future__ import annotations

import sys
import logging
from threading import Lock

from logging import Logger
from logging import Handler
from logging.handlers import (
    RotatingFileHandler,
)

from config.logging import (
    LoggerConfig,
    LoggingConfig,
    ConsoleConfig,
    FileConfig,
)

from utils.logging.formatter import (
    FormatterFactory,
)


class LoggerManager(object):
    """
    日志基础设施管理器。


    负责：

        - 创建 Logger
        - 创建 Handler
        - 释放 Handler


    不负责：

        - 业务日志封装
        - 日志调用方式
        - 日志格式定义


    生命周期：

        InfrastructureManager 管理
    """
    def __init__(
        self,
        logging_config: LoggingConfig
    ):
        self._loggers: dict[str, Logger] = dict()
        self._config = logging_config.logger
        self._lock = Lock()
        self._started = False

    # ==================================================
    # Create Resources
    # ==================================================

    def startup(self) -> None:
        if self._started:
            return
        with self._lock:
            if self._started:
                return
            for name, cfg in self._config.items():
                self._loggers[name] = self._create_logger(
                    name=name,
                    cfg=cfg
                )
            self._started = True

    def _create_logger(
        self,
        name: str,
        cfg: LoggerConfig
    ) -> Logger:
        """
        创建 Logger。
        """

        logger = logging.getLogger(
            name
        )

        logger.setLevel(
            cfg.level.value
        )

        logger.propagate = False

        #
        # Python logging 使用全局 Logger Registry
        #
        # 同名 Logger 重置handlers
        #
        if logger.handlers:
            for handler in logger.handlers:
                handler.close()
            logger.handlers.clear()

        formatter = (
            FormatterFactory.create(
                cfg.formatter
            )
        )

        if cfg.console.enable:

            logger.addHandler(
                self._create_console_handler(
                    cfg.console,
                    formatter
                )
            )

        if cfg.file.enable:

            logger.addHandler(
                self._create_file_handler(
                    cfg.file,
                    formatter
                )
            )

        return logger

    @staticmethod
    def _create_console_handler(
        console_cfg: ConsoleConfig,
        formatter: logging.Formatter,
    ) -> Handler:

        handler = logging.StreamHandler()

        handler.setLevel(
            console_cfg.level.value
        )

        handler.setFormatter(
            formatter
        )

        return handler

    @staticmethod
    def _create_file_handler(
        file_cfg: FileConfig,
        formatter: logging.Formatter,
    ) -> Handler:

        handler = RotatingFileHandler(

            filename=file_cfg.filename,

            maxBytes=file_cfg.max_bytes,

            backupCount=file_cfg.backup_count,

            encoding=file_cfg.encoding,
        )

        handler.setLevel(
            file_cfg.level.value
        )

        handler.setFormatter(
            formatter
        )

        return handler

    # ==================================================
    # Release Resources
    # ==================================================

    def shutdown(
        self
    ) -> None:
        """
        释放 Logger 资源。
        """

        for name, logger in self._loggers.items():
            handlers = (
                logger.handlers[:]
            )

            logger.handlers.clear()

            for handler in handlers:

                try:
                    handler.flush()
                    handler.close()
                except Exception as exc:
                    print(
                        {
                            "message": "close logger handler failed",
                            "detail": {
                                "name": name,
                                "handler": handler
                            }
                        },
                        exc,
                        file=sys.stderr
                    )
        self._loggers.clear()

    def logger(
        self,
        name: str="main"
    ) -> Logger:
        """
        获取 Logger。
        """
        if self._started is False:
            self.startup()
        logger = self._loggers.get(name)
        if logger is None:
            raise RuntimeError(
                "logger %s not initialized" % name
            )
        return logger


if __name__ == "__main__":
    pass