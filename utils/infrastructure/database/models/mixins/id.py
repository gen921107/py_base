#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: id.py
# @created time: 2026-07-25 17:06:01 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from __future__ import annotations

from sqlalchemy import BigInteger
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column


class IDMixin:
    """
    主键Mixin。

    提供：

        id
            自增主键。

    说明：

        所有继承该Mixin的Model
        自动拥有id字段。
    """


    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
        nullable=False,
        comment="自增主键",
    )


if __name__ == "__main__":
    pass