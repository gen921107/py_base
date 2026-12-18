#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: __init__.py
# @created time: 2026-07-30 10:11:22 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from web.handlers.register import register_handlers

__all__ = [
    register_handlers,
]


if __name__ == "__main__":
    pass