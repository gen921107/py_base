#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: manager.py
# @created time: 2026-07-16 21:13:31 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from typing import cast

from config.infrastructure.rabbitmq import RabbitMQConfig

from utils.infrastructure.base import (
    InfrastructureManager,
)

from utils.infrastructure.rabbitmq.connect import (
    ExtendedRabbitConnection,
)
from utils.infrastructure.rabbitmq.context import (
    RabbitConnectContext
)


class RabbitMQManager(
    InfrastructureManager,
):
    """
    RabbitMQ 基础设施管理器。

    管理：

        Connection

        ExtendedRabbit

    不负责：

        Channel

        Exchange

        Queue

        Binding
    """

    def __init__(
        self,
        config: RabbitMQConfig
    ):
        super().__init__()

        self._connect: ExtendedRabbitConnection | None = None
        self._config: RabbitMQConfig = config

    # ==================================================
    # Create Resources
    # ==================================================

    def _create_resources(
        self
    ) -> None:
        """
        创建 RabbitMQ 资源。
        """
        self._connect = ExtendedRabbitConnection(
            url=self._config.url,
        )

    # ==================================================
    # Release Resources
    # ==================================================

    async def _release_resources(
        self
    ) -> None:
        """
        释放 RabbitMQ 资源。
        """

        if self._connect is not None:
            await self._connect.close()

    # ==================================================
    # Clear Resources
    # ==================================================

    def _clear_resources(
        self
    ) -> None:

        self._connect = None

    # ==================================================
    # Factory
    # ==================================================

    def context(
        self
    ) -> RabbitConnectContext:

        self._ensure_ready()

        return RabbitConnectContext(
            cast(
                ExtendedRabbitConnection,
                self._connect
            )
        )

    # ==================================================
    # Health
    # ==================================================

    async def health(
        self
    ) -> bool:
        async with self.context() as conn:
            try:
                channel = await conn.channel()
                await channel.close()
                return True
            except Exception:
                raise
                return False


if __name__ == "__main__":
    pass