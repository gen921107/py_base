#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: manager.py
# @created time: 2026-07-15 00:04:38 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

# -*- coding:utf-8 -*-
"""
配置管理器
"""

from __future__ import annotations

from threading import RLock
from typing import Any

from .settings import Settings


class ConfigManager:
    """
    全局配置管理器

    负责：
        - Settings 单例
        - 配置重载
        - 配置导出

    不负责：
        - 日志
        - 配置解析
    """

    _instance: Settings | None = None

    _lock = RLock()

    @classmethod
    def get(cls) -> Settings:
        """
        获取配置实例（线程安全）
        """
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = Settings()

        return cls._instance

    @classmethod
    def reload(cls) -> Settings:
        """
        重新加载配置
        """
        with cls._lock:
            cls._instance = Settings()

        return cls._instance

    @classmethod
    def reset(cls) -> None:
        """
        清空配置缓存（主要用于测试）
        """
        with cls._lock:
            cls._instance = None

    @classmethod
    def is_loaded(cls) -> bool:
        """
        配置是否已经初始化
        """
        return cls._instance is not None

    @classmethod
    def dump(
        cls,
        *,
        mode: str = "python",
        exclude_none: bool = False,
        exclude_defaults: bool = False,
        exclude_unset: bool = False,
    ) -> dict[str, Any]:
        """
        导出配置字典
        """
        return cls.get().model_dump(
            mode=mode,
            exclude_none=exclude_none,
            exclude_defaults=exclude_defaults,
            exclude_unset=exclude_unset,
        )

    @classmethod
    def dump_json(
        cls,
        *,
        indent: int | None = 4,
        exclude_none: bool = False,
        exclude_defaults: bool = False,
        exclude_unset: bool = False,
    ) -> str:
        """
        导出 JSON
        """
        return cls.get().model_dump_json(
            indent=indent,
            exclude_none=exclude_none,
            exclude_defaults=exclude_defaults,
            exclude_unset=exclude_unset,
        )

if __name__ == "__main__":
    pass