#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: client.py
# @created time: 2026-08-05 10:36:14 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from httpx import AsyncClient


class HttpClient(
    AsyncClient
):
    """
    项目统一 HTTP Client。

    当前保持 httpx 原生行为。

    如后续出现统一需求：

        retry

        logging

        tracing

        proxy

    再进行扩展。
    """


if __name__ == "__main__":
    pass