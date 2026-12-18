#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: __init__.py
# @created time: 2026-07-25 17:09:18 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from utils.infrastructure.database.models.mixins.id import IDMixin
from utils.infrastructure.database.models.mixins.timestamp import TimestampMixin
from utils.infrastructure.database.models.mixins.soft_delete import SoftDeleteMixin


__all__ = [
    IDMixin,
    TimestampMixin,
    SoftDeleteMixin
]

if __name__ == "__main__":
    pass