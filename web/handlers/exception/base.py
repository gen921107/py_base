#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-07-30 10:00:21 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from typing import Any
from abc import ABC, abstractmethod

from fastapi import FastAPI, Request
from utils.logging import Logging


class BaseExceptionHandler(ABC):
    """
    异常处理器基类。
    """

    _exc_class: type[Exception]
    logger = Logging.main

    @classmethod
    @abstractmethod
    async def handle(
        cls,
        request: Request,
        exc: Exception,
    ):
        raise NotImplementedError

    @classmethod
    def register(
        cls,
        app: FastAPI,
    ) -> None:
        if cls._exc_class is None:
            raise RuntimeError("exception class missing")
        app.add_exception_handler(
            cls._exc_class,
            cls.handle
        )

    @classmethod
    def log_extra(
        cls,
        request: Request,
        exc: Exception,
        *,
        ctx: dict | None
    ) -> dict[str, Any]:
        ctx = ctx or dict()
        ctx.update(
            {
                "request_id": getattr(
                    request.state,
                    "request_id",
                    None
                ),
                "path": request.url.path,
                "method": request.method,
                "exception_type": type(exc).__name__,
            }
        )
        return {
            "ctx": ctx
        }

    @classmethod
    def log_exception(
        cls,
        request: Request,
        exc: Exception,
        *,
        extra: dict | None = None,
    ) -> None:
        """
        记录异常日志。
        """
        extra = extra or dict()
        cls.logger.error(
            str(exc),
            extra = cls.log_extra(
                request=request,
                exc=exc,
                ctx=extra
            ),
            exc_info=True
        )


if __name__ == "__main__":
    pass