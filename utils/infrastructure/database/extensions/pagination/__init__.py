#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: __init__.py
# @created time: 2026-07-25 19:32:37 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from utils.infrastructure.database.extensions.pagination.paginator import (
    PaginationManager,
    PaginationParams,
    PaginationResult
)

from utils.infrastructure.extensions.mixin import ExtensionMixin


class PaginationCommandMixin(ExtensionMixin):

    _attribute_name = "_pagination"

    _manager_type = PaginationManager 

    @property
    def pagination(self) -> PaginationManager:
        return self._get_manager()


__all__ = [
    PaginationResult,
    PaginationParams,
    PaginationManager,
]


if __name__ == "__main__":
    pass