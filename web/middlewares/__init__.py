#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: __init__.py
# @created time: 2026-07-29 19:07:04 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from web.middlewares.register import register_middlewares


__all__ = [
    register_middlewares
]


if __name__ == "__main__":
    pass