#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: __init__.py
# @created time: 2026-07-27 11:40:56 星期一
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from utils.infrastructure.rabbitmq.queue.queue import RabbitQueue

__all__ = [
    RabbitQueue
]


if __name__ == "__main__":
    pass