#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: __init__.py
# @created time: 2026-07-15 00:09:32 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from config.manager import ConfigManager
from config.infrastructure.infrastructure import DatabaseConfig

config = ConfigManager.get
reload_config = ConfigManager.reload

__all__ = [
    config,
    reload_config,
    DatabaseConfig
]


if __name__ == "__main__":
    pass