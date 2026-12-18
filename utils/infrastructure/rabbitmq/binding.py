#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: binding.py
# @created time: 2026-07-16 21:57:04 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

# from typing import Literal


@dataclass(
    frozen=True,
    slots=True,
)
class RabbitBinding:
    """
    RabbitMQ Binding定义。

    描述：

        Exchange -> Queue

    或：

        Exchange -> Exchange

    的路由关系。


    注意：

        本对象只负责定义。
        不负责执行bind操作。
    """


    exchange: str

    destination: str

    # destination_type: Literal[
    #     "queue",
    #     "exchange",
    # ] = "queue"

    routing_key: str = ""

    arguments: dict[str, Any] | None = None


    def __post_init__(self) -> None:

        if not self.exchange:
            raise ValueError(
                "exchange cannot be empty"
            )

        if not self.destination:
            raise ValueError(
                "destination cannot be empty"
            )


if __name__ == "__main__":
    pass