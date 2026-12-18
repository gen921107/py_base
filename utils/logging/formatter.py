#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: formatter.py
# @created time: 2026-07-15 15:21:41 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

"""
日志 Formatter 工厂。
"""

from __future__ import annotations

import json
from fastapi.encoders import jsonable_encoder

from config.types.logging import FmtType
from config.logging import FormatterConfig

from logging import Formatter, LogRecord


class BaseFormatter(
    Formatter
):

    @classmethod
    def create(
        cls,
        datefmt:str
    ):
        return cls(
            datefmt
        )

class TextFormatter(BaseFormatter):

    """
    text formatter基类
    """
    def __init__(
            self,
            datefmt: str
    ):
        fmt = (
            "[%(asctime)s]"
            "[%(levelname)s]"
            "[%(filename)s:%(lineno)d]"
            " %(message)s"
        )
        super().__init__(fmt, datefmt)


class JsonFormatter(BaseFormatter):

    """
    json formatter基类
    """
    def __init__(
            self,
            datefmt: str
    ):
        self.datefmt = datefmt
        super().__init__(datefmt=datefmt)

    def format(
        self,
        record: LogRecord
    ):
        data = {
            "level": record.levelname,
            "time": self.formatTime(record),
            "pid": record.process,
            "filename": record.filename,
            "line": record.lineno,
            "msg": record.getMessage(),
            "ctx": getattr(
                record,
                "ctx",
                dict()
            )
        }
        if record.exc_info:
            data["traceback"] = self.formatException(
                record.exc_info
            )
        return json.dumps(
            jsonable_encoder(data),
            ensure_ascii=False
        )


class FormatterFactory:
    """
    Formatter 工厂。

    负责根据配置创建日志 Formatter。

    后续如果支持：

        - JsonFormatter
        - ColorFormatter
        - UvicornFormatter
        - OpenTelemetryFormatter

    都在这里扩展。
    """
    _formatters: dict[FmtType, type[BaseFormatter]] = {
        FmtType.TEXT: TextFormatter,
        FmtType.JSON: JsonFormatter
    }

    @classmethod
    def create(
        cls,
        cnf: FormatterConfig
    ) -> BaseFormatter:
        """
        根据配置生成log formatter
        """
        formatter = cls._formatters.get(cnf.fmt_type) or JsonFormatter
        return formatter.create(cnf.datefmt)

    @classmethod
    def register(
        cls,
        fmt_type: FmtType,
        formatter_cls: type[BaseFormatter],
        overwrite: bool = False
    ):
        """
        注册logging formatter
        """
        if fmt_type in cls._formatters and not overwrite:
            raise ValueError("fmt_type %s is exists" % fmt_type)
        cls._formatters[fmt_type] = formatter_cls
        

if __name__ == "__main__":
    pass