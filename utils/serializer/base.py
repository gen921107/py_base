#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-07-26 18:24:53 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from typing import Any


class Serializer(
    ABC,
):
    """
    序列化器接口。
    """


    @classmethod
    @abstractmethod
    def dumps(
        cls,
        value: Any,
    ) -> str:
        pass


    @classmethod
    @abstractmethod
    def loads(
        cls,
        value: str,
    ) -> Any:
        pass


if __name__ == "__main__":
    pass