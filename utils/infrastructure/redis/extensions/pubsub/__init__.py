#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: __init__.py
# @created time: 2026-08-06 08:23:38 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from utils.infrastructure.redis.extensions.pubsub.pubsub import (
    RedisPubSub,
)
from utils.infrastructure.extensions.mixin import ExtensionMixin


class PubSubCommandMixin(ExtensionMixin):

    _attribute_name = "_pubsubs"

    _manager_type = RedisPubSub

    @property
    def pubsubs(self):

        return self._get_manager()


if __name__ == "__main__":
    pass