#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: schemas.py
# @created time: 2026-07-25 15:49:04 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from dataclasses import dataclass
from math import ceil
from pydantic import computed_field

from typing import Generic
from typing import TypeVar
from typing import Callable, Generic, TypeVar


T = TypeVar("T")
R = TypeVar("R")
ITEMS_TYPE = list[T]


@dataclass(
    slots=True,
)
class PaginationResult(Generic[T]):
    """
    分页结果。


    前端直接使用。
    """

    items: ITEMS_TYPE

    total: int

    page: int

    size: int

    def map(
        self,
        func: Callable[[T], R],
    ) -> "PaginationResult[R]":

        return PaginationResult(
            items=[
                func(item)
                for item in self.items
            ],
            total=self.total,
            page=self.page,
            size=self.size,
        )

    @computed_field
    @property
    def pages(self) -> int:
        if self.total == 0:
            return 0
        return ceil(
            self.total /self.size
        )

    @computed_field
    @property
    def has_next(self) -> bool:

        return self.page < self.pages

    @computed_field
    @property
    def has_previous(self) -> bool:

        return self.page > 1

    @computed_field
    @property
    def next_page(self) -> int | None:
        if not self.has_next:
            return None
        return self.page + 1

    @computed_field
    @property
    def previous_page(self) -> int | None:
        if not self.has_previous:
            return None
        return self.page - 1

    def to_dict(self) -> dict:
        return {
            "items": self.items,
            "pagination": {
                "total": self.total,
                "page": self.page,
                "size": self.size,
                "pages": self.pages,
                "has_next": self.has_next,
                "next_page": self.next_page,
                "has_previous": self.has_previous,
                "previous_page": self.previous_page
            }
        }


if __name__ == "__main__":
    pass