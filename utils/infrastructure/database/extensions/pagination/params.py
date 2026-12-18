#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: params.py
# @created time: 2026-07-25 16:02:00 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from dataclasses import dataclass


DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100


@dataclass(
    frozen=True,
    slots=True,
)
class PaginationParams:
    """
    分页参数。

    page:
        当前页。


    size:
        每页数量。
    """

    page: int = 1

    size: int = DEFAULT_PAGE_SIZE


    def __post_init__(self):

        if self.page < 1:
            raise ValueError(
                "page must be greater than 0"
            )


        if self.size < 1:
            raise ValueError(
                "size must be greater than 0"
            )


        if self.size > MAX_PAGE_SIZE:
            raise ValueError(
                f"size cannot exceed {MAX_PAGE_SIZE}"
            )


    @property
    def offset(self) -> int:
        """
        SQL offset。
        """

        return (
            self.page - 1
        ) * self.size

    @property
    def limit(self) -> int:
        return self.size


if __name__ == "__main__":
    pass