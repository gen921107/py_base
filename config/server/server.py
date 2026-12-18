#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: server.py
# @created time: 2026-07-14 21:43:18 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc


# -*- coding:utf-8 -*-
"""
Server configuration.

@author: SGS
"""

from pydantic import Field
from config.base import BaseConfig
from config.server.uvicorn import UvicornConfig
from config.server.docs import DocsConfig
from config.server.cors import CorsConfig


class ServerConfig(BaseConfig):
    """
    服务配置
    """

    debug: bool = False

    timeout: int = 30

    uvicorn: UvicornConfig = Field(
        default_factory=UvicornConfig
    )

    cors: CorsConfig = Field(
        default_factory=CorsConfig
    )

    docs: DocsConfig = Field(
        default_factory=DocsConfig
    )


if __name__ == "__main__":
    pass