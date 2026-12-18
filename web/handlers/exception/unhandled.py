#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: global.py
# @created time: 2026-07-30 16:38:05 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from fastapi import Request
from fastapi.responses import JSONResponse


from web.response import ResponseBuilder
from web.states.framework import SystemStates

from web.handlers.exception.base import (
    BaseExceptionHandler,
)


class UnhandledExceptionHandler(
    BaseExceptionHandler,
):

    _exc_class = Exception


    @classmethod
    async def handle(
        cls,
        request: Request,
        exc: Exception,
    ):

        cls.log_exception(
            request=request,
            exc=exc,
        )
        state = SystemStates.INTERNAL_ERROR

        return JSONResponse(

            status_code=state.http_status,

            content=(
                ResponseBuilder.error(
                    state=state,
                )
                .model_dump()
            )
        )


if __name__ == "__main__":
    pass