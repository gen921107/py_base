#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: scripts.py
# @created time: 2026-07-26 20:09:46 星期天
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from typing import Generic
from typing import TypeVar


T = TypeVar("T")


class ExtensionMixin(Generic[T]):

    _attribute_name: str

    _manager_type: type[T]

    def _get_manager(self) -> T:

        manager = getattr(
            self,
            self._attribute_name,
            None,
        )

        if manager is None:

            manager = self._manager_type(self)

            setattr(
                self,
                self._attribute_name,
                manager,
            )

        return manager


if __name__ == "__main__":
    pass