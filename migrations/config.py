#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: config.py
# @created time: 2026-08-08 11:56:17 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from pathlib import Path

from alembic.config import Config

from config.infrastructure.infrastructure import DatabaseConfig


class MigrationConfig:

    @staticmethod
    def create(
        database: DatabaseConfig,
        migration_path: Path,
        project_path: Path,
    ) -> Config:

        config = Config()

        config.set_main_option(
            "script_location",
            str(migration_path),
        )

        config.set_main_option(
            "prepend_sys_path",
            str(project_path),
        )

        config.set_main_option(
            "sqlalchemy.url",
            database.mysql.sync_url,
        )

        return config


if __name__ == "__main__":
    pass