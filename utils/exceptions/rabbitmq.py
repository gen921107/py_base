#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: rabbitmq.py
# @created time: 2026-07-16 13:11:49 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc



"""
RabbitMQ Exceptions.

RabbitMQ 基础设施异常定义。

仅定义基础设施异常，不包含业务异常。
"""

from __future__ import annotations

from utils.exceptions.base import InfrastructureException


class RabbitMQException(InfrastructureException):
    """
    RabbitMQ 基础异常。
    """
    pass


if __name__ == "__main__":
    pass