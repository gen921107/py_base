#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: bootstrap.py
# @created time: 2026-07-31 22:22:39 星期五
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from utils.infrastructure.factory import InfrastructureFactory


class Bootstrap:

    @classmethod
    def startup(cls):
        InfrastructureFactory.instance().startup()

    @classmethod
    async def shutdown(cls):
        await InfrastructureFactory.instance().shutdown()


if __name__ == "__main__":
    pass