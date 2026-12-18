#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: response.py
# @created time: 2026-07-29 18:56:02 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations


from typing import Any


from web.states import (
    ResponseState,
)
from web.states.framework.http import HTTPStates

from web.response.schema import ResponseSchema, T


class ResponseBuilder:

    @classmethod
    def success(
        cls,
        data: Any = None,
    ) -> ResponseSchema:

        return ResponseSchema[T](
            code=HTTPStates.SUCCESS.code,
            key=HTTPStates.SUCCESS.key,
            data=data,
        )

    @classmethod
    def error(
        cls,
        state: ResponseState,
        data: Any = None,
    ) -> ResponseSchema:

        return ResponseSchema[T](
            code=state.code,
            key=state.key,
            data=data,
        )


if __name__ == "__main__":
    pass