#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: router.py
# @created time: 2026-08-05 17:54:41 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from fastapi import APIRouter
from web.base.controller import BaseController
from web.response import ResponseSchema
from utils.http.enums import Method


class IndexController(BaseController):

    router = APIRouter(
        prefix="/index",
    )

    def include_routers(self):
        self.router.add_api_route(
            "/",
            self.index,
            methods=[
                "GET"
            ],
            response_model=ResponseSchema[dict[str, str]]
        )

    def index(self) -> ResponseSchema[dict[str, str]]:
        return self.response.success(
            data={
                "message": "Welcome to the API!"
            }
        )


if __name__ == "__main__":
    pass