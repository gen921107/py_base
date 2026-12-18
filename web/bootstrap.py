#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: bootstrap.py
# @created time: 2026-07-29 18:33:33 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from fastapi import FastAPI

from web.router import register_web_routers
from web.middlewares import register_middlewares
from web.handlers import register_handlers


def register_web(
    app: FastAPI,
) -> None:
    """
    注册业务应用。

    负责：

        - 业务路由
        - 业务中间件

    不负责：

        - 基础设施生命周期
        - FastAPI实例创建
    """

    register_middlewares(app)
    register_web_routers(app)
    register_handlers(app)


if __name__ == "__main__":
    pass