#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: system.py
# @created time: 2026-07-30 14:35:16 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from http import HTTPStatus

from web.states.state import ResponseState


class SystemStates:

    INTERNAL_ERROR = ResponseState(
        code=100500,
        key="framework.internal_error",
        http_status=HTTPStatus.INTERNAL_SERVER_ERROR,
    )


if __name__ == "__main__":
    pass