#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: enums.py
# @created time: 2026-08-17 13:30:17 星期一
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from enum import StrEnum


class Method(StrEnum):

    GET = "GET"

    POST = "POST"

    HEAD = "HEAD"

    PUT = "PUT"

    PATCH = "PATCH"

    DELETE = "DELETE"

    OPTIONS = "OPTIONS"


if __name__ == "__main__":
    pass