#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: mapper.py
# @created time: 2026-08-06 18:26:44 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from abc import ABC, abstractmethod
from typing import Generic, TypeVar
from web.base.schema import TSchema
from web.base.domain import TDomain
from utils.infrastructure.database.models.base import TModel


class BaseMapper(
    ABC,
    Generic[TModel, TDomain, TSchema]
):
    """
    负责数据转换
    Model <-> Domain
    Domain <-> Schema
    """

    def __init__(
        self,
        model: type[TModel],
        domain: type[TDomain],
        schema: type[TSchema]
    ):
        self.model = model
        self.domain = domain
        self.schema = schema

    @abstractmethod
    def model_to_domain(self, model) -> TDomain:
        """
        将数据库模型转换为领域模型。
        """
        raise NotImplementedError

    @abstractmethod
    def domain_to_model(self, domain) -> TModel:
        """
        将领域模型转换为数据库模型。
        """
        raise NotImplementedError

    @abstractmethod
    def domain_to_schema(self, domain) -> TSchema:
        """
        将领域模型转换为Schema。
        """
        raise NotImplementedError

    @abstractmethod
    def schema_to_domain(self, schema) -> TDomain:
        """
        将Schema转换为领域模型。
        """
        raise NotImplementedError


TMapper = TypeVar(
    "TMapper",
    bound=BaseMapper
)


if __name__ == "__main__":
    pass