#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-08-05 11:01:42 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from copy import copy
from typing import TypeVar
from dataclasses import dataclass, asdict


@dataclass(
    slots=True,
    frozen=True,
    kw_only=True,
)
class BaseDomain:
    """
    领域模型基类。

    所有业务领域对象继承此类。

    领域模型只描述业务概念，
    不负责：

        数据库持久化

        HTTP 序列化

        配置管理
    """

    def dump(self) -> dict:
        """
        转换为字典。
        """
        return asdict(self)

    def clone(self):
        """
        浅拷贝领域对象。
        """
        return copy(self)

    def update(
        self,
        **kwargs,
    ):
        """
        更新对象属性。
        """
        for key, value in kwargs.items():

            if key not in self.__dataclass_fields__:
                raise AttributeError(
                    f"{self.__class__.__name__} has no attribute '{key}'"
                )

            setattr(
                self,
                key,
                value,
            )

        return self

    def merge(
        self,
        **kwargs,
    ):
        obj = self.clone()
        obj.update(**kwargs)
        return obj


TDomain = TypeVar(
    "TDomain",
    bound=BaseDomain
)


if __name__ == "__main__":
    pass