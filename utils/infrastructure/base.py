#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-07-14 18:34:52 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

"""
基础设施管理器

定义所有基础设施（Database、Redis、RabbitMQ 等）的统一生命周期。

职责：
    - 定义基础设施初始化接口
    - 定义资源释放接口
    - 提供统一的初始化状态判断

设计说明：
    InfrastructureManager 仅负责描述生命周期，
    不负责具体资源的创建。

    所有基础设施管理器都应继承该类。

生命周期：

    initialize()
        ↓
    使用资源
        ↓
    dispose()

线程安全：
    子类应使用 _lock 保证 initialize() 和 dispose() 的线程安全。
"""

from __future__ import annotations


from abc import ABC
from abc import abstractmethod

from threading import Lock


from utils.infrastructure.lifecycle import (
    ManagerState,
    ManagerLifecycleMixin,
)
from utils.infrastructure.context.base import ResourceContext


class InfrastructureManager(
    ABC,
    ManagerLifecycleMixin
):
    """
    基础设施管理器。


    负责：

        生命周期管理

        状态管理

        初始化并发控制


    不负责：

        具体资源创建

        具体资源释放


    子类：

        DatabaseManager

        RedisManager

        RabbitMQManager

        ...
    """

    def __init__(self):
        self._lock: Lock = Lock()
        super().__init__()

    def initialize(
        self,
    ) -> None:
        """
        初始化资源。


        子类不应该重写。


        通过：

            _create_resources()

        创建具体资源。
        """

        if not self.is_new:
            return

        with self._lock:
            # double check lock
            if not self.is_new:
                return

            self._set_state(
                ManagerState.INITIALIZING
            )
            # 子类应该在_create_resources中进行捕捉
            # 并进行类型转换
            try:
                self._create_resources()
                self._set_state(
                    ManagerState.ACTIVE
                )
            except Exception:
                self._set_state(
                    ManagerState.FAILED
                )
                self._clear_resources()
                raise

    def _ensure_ready(
        self,
    ) -> None:
        # 只有NEW状态才可以进行初始化
        if not self.is_new:
            return
        self.initialize()

        if not self.is_active:
            self._set_state(
                ManagerState.FAILED
            )
            raise RuntimeError(
                f"{self.__class__.__name__} initialize failed"
            )


    # ==================================================
    # Dispose
    # ==================================================

    async def dispose(
        self,
    ) -> None:
        """
        释放资源。


        子类不应该重写。


        通过：

            _release_resources()

            _clear_resources()

        完成释放。
        """


        if self.is_closed:
            return

        with self._lock:

            if self.is_closed:
                return

            self._set_state(
                ManagerState.CLOSING
            )

            try:

                await self._release_resources()

            finally:

                self._clear_resources()

                self._set_state(
                    ManagerState.CLOSED
                )

    # ==================================================
    # Reset
    # ==================================================

    def _reset(
        self,
    ) -> None:
        """
        强制恢复初始状态。


        用于：

            单元测试

            热加载


        不用于：

            dispose

            初始化失败
        """

        self._clear_resources()

        self._set_state(
            ManagerState.NEW
        )

    # ==================================================
    # Resource hooks
    # ==================================================

    @abstractmethod
    def _create_resources(
        self,
    ) -> None:
        """
        创建资源。
        """

        raise NotImplementedError

    @abstractmethod
    async def _release_resources(
        self,
    ) -> None:
        """
        释放资源。
        """

        raise NotImplementedError

    @abstractmethod
    def _clear_resources(
        self,
    ) -> None:
        """
        清空资源引用。
        """

        raise NotImplementedError

    @abstractmethod
    def context() -> ResourceContext:
        raise NotADirectoryError

    @abstractmethod
    async def health(
        self
    ) -> bool:
        """
        健康检查  有子类实现
        """
        raise NotImplementedError
