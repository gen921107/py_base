#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: exchange.py
# @created time: 2026-07-27 10:53:11 星期一
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations
from typing import Any
from aio_pika import ExchangeType
from aio_pika.abc import (
    AbstractExchange,
    AbstractRobustConnection
)


class RabbitExchange:
    """
    RabbitMQ Exchange 操作入口。

    负责：

        - 获取 Client Channel
        - 声明 Exchange

    不负责：

        - Exchange 生命周期
        - Exchange 缓存
        - Publish
        - Binding
    """

    def __init__(
        self,
        client: AbstractRobustConnection,
    ) -> None:

        self._client = client


    async def declare(
        self,
        *,
        name: str,
        exchange_type: ExchangeType,
        durable: bool = True,
        auto_delete: bool = False,
        internal: bool = False,
        passive: bool = False,
        arguments: dict[str, Any] | None = None,
    ) -> AbstractExchange:

        channel = (
            await self._client.channel()
        )

        return await channel.declare_exchange(
            name=name,
            type=exchange_type,
            durable=durable,
            auto_delete=auto_delete,
            internal=internal,
            passive=passive,
            arguments=arguments,
        )


if __name__ == "__main__":
    pass