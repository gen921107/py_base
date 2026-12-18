#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-07-30 14:40:44 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from typing import Any
from web.states import ResponseState
from fastapi.exceptions import HTTPException
from utils.serializer.json import JsonSerializer


class StateException(
    HTTPException,
):

    def __init__(
        self,
        state: ResponseState,
        detail: dict[str, Any] | None =None,
        headers: dict[str, str] | None = None
    ):
        self._state = state

        super().__init__(
            status_code=state.http_status,
            detail=detail,
            headers=headers
        )

    @property
    def state(self) -> ResponseState:
        return self._state

    def __str__(self) -> str:
        return JsonSerializer.tightly_dumps(
            {
                "message": self.state.key,
                "detail": self.detail
            }
        )


if __name__ == "__main__":
    pass