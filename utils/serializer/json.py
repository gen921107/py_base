#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: json.py
# @created time: 2026-07-26 18:25:19 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations


import json

from typing import Any

from utils.serializer.base import (
    Serializer,
)
from fastapi.encoders import jsonable_encoder


class JsonSerializer(
    Serializer,
):
    """
    JSON序列化器。
    """

    @classmethod
    def dumps(
        cls,
        value: Any,
    ) -> str:

        return json.dumps(
            jsonable_encoder(value),
            ensure_ascii=False,
        )

    @classmethod
    def loads(
        cls,
        value: str,
    ) -> Any:

        return json.loads(
            value,
        )

    @classmethod
    def tightly_dumps(
        cls,
        value: Any,
    ) -> str:
        """
        json序列化
        分隔符为(",", ":")
        """
        return json.dumps(
            jsonable_encoder(value),
            separators=(",", ":"),
            ensure_ascii=False
        )


if __name__ == "__main__":
    pass