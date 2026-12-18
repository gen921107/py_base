#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: register.py
# @created time: 2026-07-29 19:02:43 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from fastapi import FastAPI
from fastapi.middleware.cors import (
    CORSMiddleware,
)

from config import config
from web.middlewares.request_id import (
    RequestIDMiddleware
)


def register_middlewares(
    app: FastAPI,
) -> None:
    """
    注册 Web 层中间件。

    只注册基础设施相关中间件。
    """
    cfg = config().server.cors

    # 跨域中间件
    app.add_middleware(
        CORSMiddleware,

        allow_origins=(
            cfg.allow_origins
        ),

        allow_credentials=(
            cfg.allow_credentials
        ),

        allow_methods=(
            cfg.allow_methods
        ),

        allow_headers=(
            cfg.allow_headers
        ),
    )
    # X-Request-ID中间件
    app.add_middleware(RequestIDMiddleware)



if __name__ == "__main__":
    pass