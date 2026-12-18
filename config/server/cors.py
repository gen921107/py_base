#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: cors.py
# @created time: 2026-08-05 16:30:37 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from pydantic import Field
from config.base import BaseConfig


class CorsConfig(BaseConfig):
    """
    CORS 配置
    """

    allow_origins: list[str] = Field(default_factory=lambda: ["*"])

    allow_credentials: bool = True

    allow_methods: list[str] = Field(default_factory=lambda: ["*"])

    allow_headers: list[str] = Field(default_factory=lambda: ["*"])


if __name__ == "__main__":
    pass