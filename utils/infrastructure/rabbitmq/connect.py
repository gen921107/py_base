#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: client.py
# @created time: 2026-07-27 09:43:53 星期一
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations


from aio_pika.robust_connection import (
    RobustConnection,
)


from utils.infrastructure.rabbitmq.extensions.exchange import (
    ExchangeMixin,
)


from utils.infrastructure.rabbitmq.extensions.queue import (
    QueueMixin,
)



class ExtendedRabbitConnection(
    ExchangeMixin,
    QueueMixin,
    RobustConnection,
):
    """
    RabbitMQ扩展客户端。


    基础能力：

        aio-pika RobustConnection


    扩展能力：

        exchanges

        queues


    说明：

        不重新封装aio-pika原生命令。

        原生命令直接继承：

            channel()

            close()

            reconnect()

            is_closed

            connected

            ...


        只增加项目扩展能力。
    """

    async def ensure_connected(
        self
    ) -> None:
        """
        确保连接已建立。

        如果连接未建立，则尝试重新连接。
        """
        if not self.connected.is_set():
            await self.connect()
    

if __name__ == "__main__":
    pass