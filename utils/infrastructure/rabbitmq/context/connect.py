#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: connect.py
# @created time: 2026-07-31 09:31:34 星期五
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from aio_pika.exceptions import AMQPError

from utils.infrastructure.context import (
    ResourceContext,
)

from utils.infrastructure.rabbitmq.connect import (
    ExtendedRabbitConnection,
)

from utils.exceptions.rabbitmq import (
    RabbitMQException,
)


class RabbitConnectContext(
    ResourceContext,
):

    def __init__(
        self,
        connection: ExtendedRabbitConnection,
    ) -> None:

        super().__init__()

        self._connection = connection

    async def __aenter__(
        self,
    ) -> ExtendedRabbitConnection:
        self._activate()
        await self._connection.ensure_connected()
        return self._connection

    async def __aexit__(
        self,
        exc_type,
        exc_val,
        exc_tb,
    ) -> None:
        self._close()

        if isinstance(
            exc_val,
            AMQPError,
        ):
            raise RabbitMQException(
                "rabbitmq operation failed"
            ) from exc_val


if __name__ == "__main__":
    pass