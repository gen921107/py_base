#!/usr/bin/env python
# -*- coding=utf8 -*-

import asyncio
import pytest
from logging import INFO
from pytest import Parser, FixtureRequest

from utils.logging import Logging
from utils.infrastructure import Infrastructure

logger = Logging.main

if logger.level > INFO:
    logger.setLevel("INFO")


def pytest_addoption(parser: Parser):
    """
    添加自定义命令行参数
    """
    parser.addoption("--dev", "--develop", action="store_true", help="是否是开发环境")


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.get_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
def redis_cli():
    cli = Infrastructure.redis.main
    yield cli


@pytest.fixture(scope="session")
def database_cli():
    cli = Infrastructure.database.main
    yield cli


@pytest.fixture(scope="function")
async def db_session():
    cli = Infrastructure.database.main
    async with cli.context() as session:
        yield session


@pytest.fixture(scope="function")
async def redis_session():
    cli = Infrastructure.redis.main
    async with cli.context() as session:
        yield session


@pytest.fixture(scope="session")
def is_develop(request: FixtureRequest):
    return request.config.getoption("--develop")
