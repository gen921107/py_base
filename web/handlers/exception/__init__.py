#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: __init__.py
# @created time: 2026-07-30 10:09:41 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from web.handlers.exception.state import StateExceptionHandler
from web.handlers.exception.validation import ValidationExceptionHandler
from web.handlers.exception.unhandled import UnhandledExceptionHandler
from web.handlers.exception.infrastructure import InfrastructureExceptionHandler

__init__ = [
    StateExceptionHandler,
    ValidationExceptionHandler,
    UnhandledExceptionHandler,
    InfrastructureExceptionHandler,
]


if __name__ == "__main__":
    pass