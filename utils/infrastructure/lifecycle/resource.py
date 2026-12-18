#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: manager.py
# @created time: 2026-07-26 15:57:16 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from utils.infrastructure.lifecycle.enums import ResourceState

from utils.infrastructure.lifecycle.base import LifecycleMixin


class ResourceLifecycleMixin(LifecycleMixin):
    """
    Manager 生命周期。

    管理：

        initialize

        dispose
    """

    def __init__(
        self,
    ) -> None:

        super().__init__(ResourceState)


if __name__ == "__main__":
    pass