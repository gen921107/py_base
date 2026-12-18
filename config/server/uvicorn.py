#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: uvicorn.py
# @created time: 2026-08-05 16:29:07 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from pydantic import Field
from config.base import BaseConfig


class UvicornConfig(BaseConfig):
    """
    Uvicorn 配置
    """
    host: str = "0.0.0.0"

    port: int = Field(
        default=8000,
        ge=1025,
        le=65535,
    )

    workers: int = 1

    reload: bool = False

    access_log: bool = True

    proxy_headers: bool = True

    forwarded_allow_ips: str = "127.0.0.1"


if __name__ == "__main__":
    pass