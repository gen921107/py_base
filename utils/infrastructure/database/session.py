#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: session.py
# @created time: 2026-08-06 09:01:42 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from sqlalchemy.ext.asyncio import AsyncSession

from utils.infrastructure.database.extensions import (
    PaginationCommandMixin
)


class ExtendedAsyncSession(
    PaginationCommandMixin,
    AsyncSession
):
    """
    扩展AsyncSession
    添加 pagination 扩展
    添加方法：
        session.pagination.paginate
    """


if __name__ == "__main__":
    pass