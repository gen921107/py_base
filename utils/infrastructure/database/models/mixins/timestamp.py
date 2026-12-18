#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: timestamp.py
# @created time: 2026-07-25 17:06:49 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from common.funcs import utc_now


class TimestampMixin:
    """
    时间字段Mixin。

    提供：

        created_at
        updated_at

    时间统一使用 UTC。
    """


    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=utc_now,
        index=True,
        comment="创建时间(UTC)"
    )


    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=utc_now,
        onupdate=utc_now,
        index=True,
        comment="更新时间(UTC)"
    )


if __name__ == "__main__":
    pass