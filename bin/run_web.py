#!/usr/bin/env python
# -*- coding=utf8 -*-

from __future__ import annotations

from fastapi import FastAPI

from config import config

from web.lifespan import lifespan
from web.bootstrap import register_web
from app.bootstrap import register_app


def create_app() -> FastAPI:

    server_config = config().server

    app = FastAPI(
        title="FastAPI",
        version="0.1.0",
        debug=server_config.debug,
        lifespan=lifespan,
        description="This is a demo",

        docs_url=(
            server_config.docs.docs_url
            if server_config.docs.enable
            else None
        ),

        redoc_url=(
            server_config.docs.redoc_url
            if server_config.docs.enable
            else None
        ),

        openapi_url=(
            server_config.docs.openapi_url
            if server_config.docs.enable
            else None
        ),
    )

    register_web(app)
    register_app(app)

    return app


def main() -> None:

    import uvicorn

    server_config = config().server.uvicorn

    uvicorn.run(
        "bin.run_web:create_app",
        factory=True,
        host=server_config.host,
        port=server_config.port,
        workers=server_config.workers,
        reload=server_config.reload,
        access_log=server_config.access_log,
        proxy_headers=server_config.proxy_headers,
        forwarded_allow_ips=server_config.forwarded_allow_ips,
        loop="asyncio",
        log_config=None,
    )


if __name__ == "__main__":
    main()