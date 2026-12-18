#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: docs.py
# @created time: 2026-08-05 16:29:54 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from config.base import BaseConfig


class DocsConfig(BaseConfig):
    """
    OpenAPI 文档配置
    """
    enable: bool = True

    docs_url: str = "/docs"

    redoc_url: str = "/redoc"

    openapi_url: str = "/openapi.json"


if __name__ == "__main__":
    pass