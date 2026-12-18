#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: schema.py
# @created time: 2026-07-29 18:55:43 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from pydantic import Field
from typing import Generic, TypeVar


from web.base.schema import BaseSchema
from web.states.framework.http import HTTPStates



T = TypeVar("T")


class ResponseSchema(
    BaseSchema,
    Generic[T],
):
    """
    API 统一响应。
    """

    code: int = Field(
        default=HTTPStates.SUCCESS.code,
        description="状态码",
    )

    key: str = Field(
        default=HTTPStates.SUCCESS.key,
        description="国际唯一标识",
    )

    data: T | None = None


if __name__ == "__main__":
    pass