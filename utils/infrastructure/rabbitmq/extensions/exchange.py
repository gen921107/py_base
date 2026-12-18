#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: exchange.py
# @created time: 2026-07-27 09:58:16 星期一
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from utils.infrastructure.extensions.mixin import ExtensionMixin
from utils.infrastructure.rabbitmq.exchange import RabbitExchange

class ExchangeMixin(ExtensionMixin):

    _attribute_name = "_exchanges"

    _manager_type = RabbitExchange


    @property
    def exchanges(
        self,
    ) -> RabbitExchange:

        return self._get_manager()


if __name__ == "__main__":
    pass