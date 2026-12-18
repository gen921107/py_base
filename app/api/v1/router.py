#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: router.py
# @created time: 2026-08-05 17:54:41 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from fastapi import APIRouter
from web.base.controller import BaseController
from app.api.v1.index.router import IndexController


class V1Controller(BaseController):

    router = APIRouter(
        prefix="/v1",
    )

    def include_routers(self):
        IndexController().register(self.router)


if __name__ == "__main__":
    pass