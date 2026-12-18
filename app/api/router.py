#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: router.py
# @created time: 2026-08-05 17:54:41 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from fastapi import APIRouter
from app.api.v1.router import V1Controller
from web.base.controller import BaseController


class ApiController(BaseController):

    router = APIRouter(
        prefix="/api",
    )

    def include_routers(self):
        V1Controller().register(self.router)


if __name__ == "__main__":
    pass