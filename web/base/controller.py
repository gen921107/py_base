#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: controller.py
# @created time: 2026-08-06 18:53:05 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from typing import Any
from abc import ABC, abstractmethod

from fastapi import APIRouter

from web.states import ResponseState
from web.exceptions import StateException
from web.response import ResponseBuilder


class BaseController(
    ABC,
):
    """
    Controller 基类。

    负责：

        - 创建模块Router
        - 注册模块接口

    不负责：

        - Service业务
        - Repository
        - Database
    """
    router: APIRouter
    _registered: bool = False
    response = ResponseBuilder

    def register(
        self,
        parent_router: APIRouter,
    ):
        """
        注册Controller。

        parent_router:
            上级API Router
        """
        cls = type(self)
        if cls._registered:
            return
        self.include_routers()

        parent_router.include_router(
            self.router
        )
        cls._registered = True

    @abstractmethod
    def include_routers(
        self,
    ):
        """
        添加当前模块路由。
        """
        raise NotImplementedError

    @staticmethod
    def raise_state(
        state: ResponseState,
        detail: dict[str, Any] | None = None,
        header: dict[str, Any] | None = None,
    ):
        raise StateException(
            state=state,
            detail=detail,
            headers=header
        )


if __name__ == "__main__":
    pass