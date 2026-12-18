#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: infrastructure.py
# @created time: 2026-08-04 08:54:33 星期二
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
from utils.exceptions.base import InfrastructureException


class InfrastructureExceptionHandler(
    BaseExceptionHandler,
):

    _exc_class = InfrastructureException


    @classmethod
    async def handle(
        cls,
        request: Request,
        exc: InfrastructureException,
    ):
        cls.log_exception(
            request=request,
            exc=exc,
            extra={
                "detail": exc.detail,
            }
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