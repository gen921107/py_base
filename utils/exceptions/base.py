#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-07-14 20:36:11 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from typing import Any
from utils.serializer.json import JsonSerializer


class InternalException(Exception):
    """
    内部异常基类
    所有内部异常均应继承此类
    """

    def __init__(
        self,
        message: str = "",
        *,
        detail: Any | None = None
    ):
        self.message = message
        self.detail = detail
        super().__init__(self.message)

    def __str__(self):
        return JsonSerializer.tightly_dumps(
            {
                "message": self.message,
                "detail": self.detail
            }
        )


class InfrastructureException(InternalException):
    """
    基础设施异常基类
    """
    pass


if __name__ == "__main__":
    pass