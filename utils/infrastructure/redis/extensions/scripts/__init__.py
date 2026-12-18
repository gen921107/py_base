#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: __init__.py
# @created time: 2026-07-16 11:03:10 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from __future__ import annotations

from typing import cast
from utils.infrastructure.extensions.mixin import (
    ExtensionMixin,
)

from utils.infrastructure.redis.extensions.scripts.scripts import (
    RedisScripts,
)

class ScriptsCommandMixin(ExtensionMixin):

    _attribute_name = "_scripts"

    _manager_type = RedisScripts

    @property
    def scripts(self) -> RedisScripts:

        return cast(
            RedisScripts,
            self._get_manager()
        )

if __name__ == "__main__":
    pass