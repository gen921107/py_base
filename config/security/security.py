#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: security.py
# @created time: 2026-08-05 16:13:00 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from config.base import BaseConfig


class SecurityConfig(BaseConfig):
    """
    服务配置
    """
    secret: str = ""


if __name__ == "__main__":
    pass