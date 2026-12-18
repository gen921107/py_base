#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: queue.py
# @created time: 2026-07-27 11:40:32 星期一
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from typing import Any

from aio_pika.abc import (
    AbstractQueue,
    AbstractRobustConnection
)


class RabbitQueue:
    """
    RabbitMQ Queue 操作入口。

    负责：

        - 获取 Client Channel
        - 声明 Queue


    不负责：

        - Queue 生命周期
        - Consumer 管理
        - Binding
        - Message处理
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
        durable: bool = True,
        exclusive: bool = False,
        auto_delete: bool = False,
        passive: bool = False,
        arguments: dict[str, Any] | None = None,
    ) -> AbstractQueue:
        """
        声明 Queue。
        """

        channel = (
            await self._client.channel()
        )


        return await channel.declare_queue(
            name=name,
            durable=durable,
            exclusive=exclusive,
            auto_delete=auto_delete,
            passive=passive,
            arguments=arguments,
        )


if __name__ == "__main__":
    pass