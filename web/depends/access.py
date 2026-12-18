#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: access.py
# @created time: 2026-12-17 21:52:24 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from functools import lru_cache
from ipaddress import ip_address, ip_network

from fastapi import HTTPException, Request, status


@lru_cache(maxsize=128)
def parse_networks(
    allow_ips: str,
) -> tuple:
    """
    解析 IP / CIDR 白名单。
    """

    return tuple(
        ip_network(item.strip(), strict=False)
        for item in allow_ips.split(",")
        if item.strip()
    )


class IPAccess:
    """
    IP 白名单访问控制依赖。

    *:
        允许所有来源。

    空字符串:
        拒绝所有访问。

    IP / CIDR:
        仅允许匹配的来源。
    """

    def __init__(
        self,
        allow_ips: str = "",
    ) -> None:

        self.allow_ips = allow_ips.strip()

        self.allow_all = self.allow_ips == "*"

        self.networks = (
            ()
            if self.allow_all
            else parse_networks(self.allow_ips)
        )

    async def __call__(
        self,
        request: Request,
    ) -> None:

        if self.allow_all:
            return

        client = request.client

        if client is None:
            self._deny()

        try:
            client_ip = ip_address(client.host)
        except ValueError:
            self._deny()

        if client_ip.is_loopback:
            return

        if any(
            client_ip.version == network.version
            and client_ip in network
            for network in self.networks
        ):
            return

        self._deny()

    @staticmethod
    def _deny() -> None:

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied",
        )


if __name__ == "__main__":
    pass