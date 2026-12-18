#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: validation.py
# @created time: 2026-07-30 14:44:44 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from web.response import ResponseBuilder
from web.states.framework import ValidationStates
from web.handlers.exception.base import BaseExceptionHandler


class ValidationExceptionHandler(
    BaseExceptionHandler
):

    _exc_class = RequestValidationError


    @classmethod
    async def handle(
        cls,
        request,
        exc: RequestValidationError,
    ):
        cls.logger.warning(
            str(exc),
            cls.log_extra(
                request=request,
                exc=exc,
                ctx={
                    "errors": exc.errors(),
                    "body": exc.body,
                }
            )
        )

        state = ValidationStates.ERROR
        return JSONResponse(

            status_code=state.http_status,

            content=(
                ResponseBuilder.error(
                    state=state,
                    data={
                        "errors": exc.errors(),
                        # todo : 这里的 body 可能包含敏感信息，是否需要过滤掉？
                        "body": exc.body,
                    }
                )
                .model_dump()
            )
        )


if __name__ == "__main__":
    pass