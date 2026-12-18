#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: pubsub.py
# @created time: 2026-07-26 21:54:00 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from redis.asyncio.client import PubSub

from utils.infrastructure.redis.types import (
    RedisClient,
)

from utils.infrastructure.redis.extensions.pubsub.message import (
    RedisMessage,
)


class RedisPubSub:
    """
    Redis Publish / Subscribe 管理器。

    对 Redis PubSub 提供统一封装。
    """

    def __init__(
        self,
        client: RedisClient,
    ) -> None:

        self._client = client

    async def publish(
        self,
        channel: str,
        message: RedisMessage | str,
    ) -> int:
        """
        发布消息。
        """

        payload = (
            message.dumps()
            if isinstance(message, RedisMessage)
            else message
        )

        return await self._client.publish(
            channel,
            payload,
        )

    async def subscribe(
        self,
        *channels: str,
    ) -> PubSub:
        """
        创建 PubSub 并订阅频道。
        """

        pubsub = self._client.pubsub()

        await pubsub.subscribe(
            *channels,
        )

        return pubsub

    async def unsubscribe(
        self,
        pubsub: PubSub,
        *channels: str,
    ) -> None:
        """
        取消订阅。
        """

        if channels:

            await pubsub.unsubscribe(
                *channels,
            )

        else:

            await pubsub.unsubscribe()

        await pubsub.aclose()


if __name__ == "__main__":
    pass