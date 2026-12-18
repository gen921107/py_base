#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: web.py
# @created time: 2026-12-17 21:20:22 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from pydantic import Field
from config.base import BaseConfig
from config.web.system import SystemConfig


class WebConfig(BaseConfig):
    """
    Web服务配置
    """

    system: SystemConfig = Field(
        default_factory=SystemConfig
    )


if __name__ == "__main__":
    pass