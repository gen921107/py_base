#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: http.py
# @created time: 2026-07-30 14:33:59 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from http import HTTPStatus

from web.states.state import ResponseState


class HTTPStates:
    SUCCESS = ResponseState(
        code=0,
        key="framework.ok",
        http_status=HTTPStatus.OK
    )

    BAD_REQUEST = ResponseState(
        code=100400,
        key="framework.bad_request",
        http_status=HTTPStatus.BAD_REQUEST,
    )


    UNAUTHORIZED = ResponseState(
        code=100401,
        key="framework.unauthorized",
        http_status=HTTPStatus.UNAUTHORIZED,
    )


    FORBIDDEN = ResponseState(
        code=100403,
        key="framework.forbidden",
        http_status=HTTPStatus.FORBIDDEN,
    )


    NOT_FOUND = ResponseState(
        code=100404,
        key="framework.not_found",
        http_status=HTTPStatus.NOT_FOUND,
    )


    METHOD_NOT_ALLOWED = ResponseState(
        code=100405,
        key="framework.method_not_allowed",
        http_status=HTTPStatus.METHOD_NOT_ALLOWED,
    )


if __name__ == "__main__":
    pass