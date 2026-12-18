#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: db.py
# @created time: 2026-08-08 11:57:33 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

"""
python -m bin.db current
python -m bin.db history
python -m bin.db revision --autogenerate -m "migration message"
python -m bin.db upgrade head
python -m bin.db downgrade -1
"""


from __future__ import annotations

from pathlib import Path

from alembic.config import CommandLine

from utils.infrastructure import Infrastructure

from migrations.config import (
    MigrationConfig,
)


PROJECT_PATH = Path(
    __file__
).resolve().parent.parent

MIGRATION_PATH = (
    PROJECT_PATH / "migrations"
)


def get_config():

    return MigrationConfig.create(
        Infrastructure.database.main.config,
        migration_path=MIGRATION_PATH,
        project_path=PROJECT_PATH,
    )


def main(
    argv=None,
    prog=None,
):

    command = CommandLine(
        prog=prog,
    )

    options = command.parser.parse_args(
        argv
    )

    if not hasattr(options, "cmd"):

        command.parser.error(
            "too few arguments"
        )

    command.run_cmd(
        get_config(),
        options,
    )


if __name__ == "__main__":

    main()
