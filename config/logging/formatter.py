#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: formatter.py
# @created time: 2026-08-05 16:15:49 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from config.base import BaseConfig
from config.types.logging import FmtType
from common.conts import LAYOUT_ISO_SIMPLE

# 日志
DEFAULT_LOG_FORMATTER: FmtType = FmtType.JSON
DEFAULT_LOG_DATEFMT = LAYOUT_ISO_SIMPLE


class FormatterConfig(BaseConfig):
    fmt_type: str = DEFAULT_LOG_FORMATTER
    datefmt: str = DEFAULT_LOG_DATEFMT


if __name__ == "__main__":
    pass