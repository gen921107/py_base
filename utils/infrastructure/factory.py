#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: container.py
# @created time: 2026-07-31 15:04:47 星期五
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from config import config
from config.base import BaseConfig
from config.infrastructure.infrastructure import InfrastructureConfig

from utils.infrastructure.base import InfrastructureManager
from utils.infrastructure.database.manager import DatabaseManager
from utils.infrastructure.redis.manager import RedisManager
from utils.infrastructure.rabbitmq.manager import RabbitMQManager
from utils.infrastructure.lifecycle.resource import (
    ResourceLifecycleMixin,
    ResourceState
)


class InfrastructureContainer:
    def __init__(
        self,
        managers: dict[str, InfrastructureManager],
        manager_class: type[InfrastructureManager],
        manager_config: dict[str, BaseConfig]
    ):
        self._managers = managers
        self._manager_class = manager_class
        self._manager_config = manager_config

    def get(self, name: str) -> InfrastructureManager:
        manager = self._managers.get(name)
        if manager is None:
            raise RuntimeError(
                "manager not found! manager class: %s, name: %s" % (
                    self._manager_class.__name__,
                    name
                )
            )
        return manager


    
class InfrastructureFactory(ResourceLifecycleMixin):
    # _instance: "InfrastructureFactory" | None = None
    _instance = None

    def __init__(
        self,
        infrastructure_config: InfrastructureConfig
    ) -> None:
        super().__init__()
        self.config: InfrastructureConfig = infrastructure_config
        self.database = InfrastructureContainer(
            dict(),
            DatabaseManager,
            self.config.database
        )
        self.redis = InfrastructureContainer(
            dict(),
            RedisManager,
            self.config.redis
        )
        self.rabbitmq = InfrastructureContainer(
            dict(),
            RabbitMQManager,
            self.config.rabbitmq
        )
        self._containers = (
            self.database,
            self.redis,
            self.rabbitmq,
        )

    def startup(self):
        if not self.is_new:
            return
        for container in self._containers:
            for name, cfg in container._manager_config.items():
                manager = container._manager_class(cfg)
                container._managers[name] = manager
        self._set_state(ResourceState.ACTIVE)

    async def shutdown(
        self
    ) -> None:
        if not self.is_active:
            return
        for container in self._containers:
            for _, manager in container._managers.items():
                await manager.dispose()
        self._set_state(ResourceState.CLOSED)

    async def health(
        self,
    ) -> dict[
        str,
        dict[
            str,
            bool
        ]
    ]:
        result = dict()
        for container in self._containers:
            key = container._manager_class.__name__
            result[key] = dict()
            for name, manager in container._managers.items():
                result[key][name] = await manager.health()
        return result

    @classmethod
    def instance(cls) -> "InfrastructureFactory":
        if cls._instance is None:
            cls._instance = InfrastructureFactory(
                config().infrastructure
            )
        return cls._instance

    def __call__(self, *args, **kwargs) -> None:
        raise RuntimeError(
            "InfrastructureFactory is a singleton, "
            "please use InfrastructureFactory.instance() to get the instance."
        )


if __name__ == "__main__":
    pass