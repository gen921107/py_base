#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: router.py
# @created time: 2026-07-29 18:30:59 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from fastapi import APIRouter
from web.base.controller import BaseController
from web.api.system.router import SystemController


class ApiController(BaseController):

    router = APIRouter(
        prefix="/api",
    )

    def include_routers(self):
        SystemController().register(self.router)


if __name__ == "__main__":
    pass