#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: router.py
# @created time: 2026-07-29 16:53:58 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from fastapi import APIRouter, Depends

from utils.infrastructure import Infrastructure

from web.response import ResponseSchema
from web.base.controller import BaseController
from web.states.framework.system import SystemStates
from web.depends.access import IPAccess
from config import config
from common.funcs import utc_now


class SystemController(
    BaseController
):

    router = APIRouter(
        prefix="/system",
        tags=[
            "System"
        ],
        dependencies=[
            Depends(
                IPAccess(
                    allow_ips=config().web.system.allow_ips
                )
            )
        ]
    )

    def include_routers(
        self,
    ):
        self.router.add_api_route(
            "/health",
            self.health,
            methods=[
                "GET"
            ],
            response_model=ResponseSchema[dict[str, dict[str, bool]]],
        )

        self.router.add_api_route(
            "/time",
            self.time,
            methods=["GET"],
            response_model=ResponseSchema[dict[str, str]],
        )


    async def health(
        self,
    ) -> ResponseSchema[dict[str, dict[str, bool]]]:

        services = await (
            Infrastructure.health()
        )
        if all(services.values()):
            return self.response.success(services)
        else:
            return self.response.error(
                SystemStates.INTERNAL_ERROR,
                data=services
            )

    async def time(self):
        return self.response.success(
            {
                "timestamp": str(utc_now().timestamp()),
                "datetime": utc_now().isoformat(),
            }
        )


if __name__ == "__main__":
    pass