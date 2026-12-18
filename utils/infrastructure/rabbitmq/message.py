#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: message.py
# @created time: 2026-07-16 22:03:15 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc


from __future__ import annotations

import json
from typing import Any

from aio_pika import (
    DeliveryMode,
    Message,
)


class RabbitMessage:
    """
    RabbitMQ消息构造器。

    负责：

        - 创建消息
        - 保存消息参数
        - 转换 aio-pika Message


    不负责：

        - 消息发布
        - 消息消费
        - ACK/NACK
        - 路由
    """


    def __init__(
        self,
        body: bytes,
        **options: Any,
    ) -> None:

        self._body = body

        self._options: dict[str, Any] = options


    # ==================================================
    # Factory
    # ==================================================

    @classmethod
    def from_bytes(
        cls,
        body: bytes,
        **options: Any,
    ) -> "RabbitMessage":

        return cls(
            body,
            **options,
        )


    @classmethod
    def from_text(
        cls,
        text: str,
        *,
        encoding: str = "utf-8",
        **options: Any,
    ) -> "RabbitMessage":

        options.setdefault(
            "content_type",
            "text/plain",
        )

        options.setdefault(
            "content_encoding",
            encoding,
        )

        return cls(
            text.encode(encoding),
            **options,
        )


    @classmethod
    def from_json(
        cls,
        data: Any,
        *,
        encoding: str = "utf-8",
        default=str,
        **options: Any,
    ) -> "RabbitMessage":

        options.setdefault(
            "content_type",
            "application/json",
        )

        options.setdefault(
            "content_encoding",
            encoding,
        )

        return cls(
            json.dumps(
                data,
                ensure_ascii=False,
                default=default,
            ).encode(encoding),
            **options,
        )


    # ==================================================
    # Properties
    # ==================================================

    @property
    def body(
        self,
    ) -> bytes:

        return self._body


    @property
    def options(
        self,
    ) -> dict[str, Any]:

        return self._options.copy()


    # ==================================================
    # Builder
    # ==================================================

    def set_header(
        self,
        key: str,
        value: Any,
    ) -> "RabbitMessage":

        headers = self._options.setdefault(
            "headers",
            {},
        )

        headers[key] = value

        return self


    def set_headers(
        self,
        headers: dict[str, Any],
    ) -> "RabbitMessage":

        current = self._options.setdefault(
            "headers",
            {},
        )

        current.update(headers)

        return self


    def set_persistent(
        self,
        persistent: bool = True,
    ) -> "RabbitMessage":

        self._options["delivery_mode"] = (
            DeliveryMode.PERSISTENT
            if persistent
            else DeliveryMode.NOT_PERSISTENT
        )

        return self


    # ==================================================
    # Convert
    # ==================================================

    def to_message(
        self,
    ) -> Message:
        """
        转换为 aio-pika Message。
        """

        return Message(
            body=self._body,
            **self._options,
        )


    # ==================================================
    # Clone
    # ==================================================

    def clone(
        self,
    ) -> "RabbitMessage":

        options = self._options.copy()


        if "headers" in options:

            options["headers"] = (
                options["headers"].copy()
            )


        return RabbitMessage(
            self._body,
            **options,
        )


    # ==================================================
    # Debug
    # ==================================================

    def __repr__(
        self,
    ) -> str:

        return (
            "RabbitMessage("
            f"body={len(self._body)} bytes, "
            f"options={self._options}"
            ")"
        )


if __name__ == "__main__":
    pass