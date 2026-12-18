#!/usr/bin/env python
# -*- coding=utf8 -*-
'''
Author: xiangcai
Date: 2022-03-10 17:41:53
LastEditors: xiangcai
LastEditTime: 2022-03-11 10:40:21
Description: file content
'''
from fastapi import WebSocket, status
from starlette.websockets import WebSocketState

from utils.logging import Logging

logger = Logging.main


class WebsocketManager:
    """单个 WebSocket 连接管理"""

    def __init__(self, websocket: WebSocket):
        self.websocket = websocket

    async def connect(self):
        await self.websocket.accept()

    async def disconnect(self):
        if self.websocket.application_state == WebSocketState.CONNECTED:
            await self.websocket.close(
                code=status.WS_1000_NORMAL_CLOSURE
            )

    async def send_message(self, message: str):
        await self.websocket.send_text(message)

    async def send_json(self, data):
        await self.websocket.send_json(data)

    async def receive_message(self) -> str:
        return await self.websocket.receive_text()

    async def __aenter__(self):
        await self.connect()
        return self

    async def __aexit__(self, exc_type, exc_value, exc_trace):
        try:
            await self.disconnect()
        except Exception:
            logger.exception("WebSocket disconnect failed")

        if exc_type is not None:
            logger.error(
                "WebSocket handler error",
                exc_info=(exc_type, exc_value, exc_trace),
            )

        return False


if __name__ == '__main__':
    pass
