#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: settings.py
# @created time: 2026-07-14 23:39:22 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from pydantic import Field
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

from common.conts import UTF8

from config.server import ServerConfig
from config.infrastructure.infrastructure import InfrastructureConfig
from config.logging import LoggingConfig
from config.security.security import SecurityConfig
from config.web.web import WebConfig
from config.app.app import AppConfig

# env配置文件的路径
ENV_PATH = Path("/etc/py_base/.env")
ENV_FILE = (
    ENV_PATH
    if ENV_PATH.is_file() else
    None
)


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding=UTF8,
        env_nested_delimiter="__",
        extra="ignore",
        case_sensitive=False,
    )

    server: ServerConfig = Field(
        default_factory=ServerConfig
    )
    logging: LoggingConfig = Field(
        default_factory=LoggingConfig
    )

    infrastructure: InfrastructureConfig = Field(
        default_factory=InfrastructureConfig
    )
    security: SecurityConfig = Field(
        default_factory=SecurityConfig
    )

    web: WebConfig = Field(
        default_factory=WebConfig
    )

    app: AppConfig = Field(
        default_factory=AppConfig
    )


if __name__ == "__main__":
    pass