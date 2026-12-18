#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: request_id.py
# @created time: 2026-07-29 19:04:19 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations


import uuid


from starlette.middleware.base import (
    BaseHTTPMiddleware,
)

from starlette.requests import (
    Request,
)

from starlette.responses import (
    Response,
)



REQUEST_ID_HEADER = "X-Request-ID"



class RequestIDMiddleware(
    BaseHTTPMiddleware,
):
    """
    请求ID中间件。

    负责：

        - 生成request_id
        - 写入request.state
        - 写入response header


    不负责：

        - 日志记录
        - 链路追踪
    """


    async def dispatch(
        self,
        request: Request,
        call_next,
    ) -> Response:


        request_id = (
            request.headers.get(
                REQUEST_ID_HEADER
            )
            or str(uuid.uuid4())
        )


        request.state.request_id = (
            request_id
        )


        response = await call_next(
            request
        )


        response.headers[
            REQUEST_ID_HEADER
        ] = request_id


        return response


if __name__ == "__main__":
    pass