#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: system.py
# @created time: 2026-12-17 21:22:05 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from typing import Literal

from pydantic import Field

from config.base import BaseConfig


class SystemConfig(BaseConfig):
    """
    系统接口访问控制配置
    """

    allow_ips: str = ""


if __name__ == "__main__":
    pass