#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: router.py
# @created time: 2026-07-29 18:30:59 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from fastapi import FastAPI

from web.api.router import ApiController


def register_web_routers(
    app: FastAPI,
) -> None:
    ApiController().register(app)


if __name__ == "__main__":
    pass