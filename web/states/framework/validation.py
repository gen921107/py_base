#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: validation.py
# @created time: 2026-07-30 14:34:52 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from http import HTTPStatus

from web.states.state import ResponseState


class ValidationStates:

    ERROR = ResponseState(
        code=100422,
        key="framework.validation_error",
        http_status=HTTPStatus.UNPROCESSABLE_ENTITY,
    )


if __name__ == "__main__":
    pass