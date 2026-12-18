#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: router.py
# @created time: 2026-07-29 16:42:13 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from fastapi import FastAPI
from app.api.router import ApiController


def register_app_routers(
    app: FastAPI
):
    # 将api router注册到app
    ApiController().register(app)


if __name__ == "__main__":
    pass