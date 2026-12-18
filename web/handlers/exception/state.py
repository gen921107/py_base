#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: business.py
# @created time: 2026-07-30 10:02:36 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from fastapi.responses import JSONResponse


from web.response import (
    ResponseBuilder,
)
from web.exceptions import StateException

from web.handlers.exception.base import BaseExceptionHandler


class StateExceptionHandler(
    BaseExceptionHandler,
):
    _exc_class = StateException

    @classmethod
    async def handle(
        cls,
        request,
        exc: StateException,
    ):
        cls.logger.warning(
            str(exc),
            extra = cls.log_extra(
                request=request,
                exc=exc,
                ctx={
                    "detail": exc.detail,
                }
            )
        )

        return JSONResponse(
            status_code=exc.state.http_status,

            content=ResponseBuilder.error(
                state=exc.state,
                data=exc.detail,
            ).model_dump()
        )


if __name__ == "__main__":
    pass