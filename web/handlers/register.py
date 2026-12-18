#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: register.py
# @created time: 2026-07-30 10:09:08 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from fastapi import FastAPI

from web.handlers.exception import (
    StateExceptionHandler,
    ValidationExceptionHandler,
    UnhandledExceptionHandler,
    InfrastructureExceptionHandler,
)


def register_handlers(
    app: FastAPI,
) -> None:
    ValidationExceptionHandler.register(app)
    StateExceptionHandler.register(app)
    InfrastructureExceptionHandler.register(app)
    UnhandledExceptionHandler.register(app)


if __name__ == "__main__":
    pass