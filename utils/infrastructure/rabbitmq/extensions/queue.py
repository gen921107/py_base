#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: queue.py
# @created time: 2026-07-27 09:59:31 星期一
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from utils.infrastructure.extensions.mixin import (
    ExtensionMixin,
)

from utils.infrastructure.rabbitmq.queue import (
    RabbitQueue,
)


class QueueMixin(
    ExtensionMixin[RabbitQueue],
):
    """
    RabbitMQ Queue 扩展入口。
    """

    _attribute_name = "_queues"

    _manager_type = RabbitQueue


    @property
    def queues(
        self,
    ) -> RabbitQueue:

        return self._get_manager()


if __name__ == "__main__":
    pass