#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: env.py
# @created time: 2026-08-08 11:46:43 星期六
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from alembic import context
from sqlalchemy import engine_from_config
from sqlalchemy import pool


# ============================================================
# ORM Models
# ============================================================
#
# 这里的 import 不是为了直接使用 Model，
# 而是确保所有 ORM Model 注册到 Base.metadata。
#
from app.models_strap import (
    BaseModel,
)


# Alembic Config
config = context.config

# ============================================================
# Metadata
# ============================================================

target_metadata = BaseModel.metadata


# ============================================================
# Offline Migration
# ============================================================

def run_migrations_offline() -> None:
    """
    离线模式。

    不建立数据库连接，
    只生成 SQL。
    """

    url = config.get_main_option(
        "sqlalchemy.url"
    )

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={
            "paramstyle": "named",
        },
        compare_type=True,
        compare_server_default=True,
    )

    with context.begin_transaction():

        context.run_migrations()


# ============================================================
# Online Migration
# ============================================================

def run_migrations_online() -> None:
    """
    在线模式。

    使用同步 SQLAlchemy Engine
    执行数据库迁移。
    """

    connectable = engine_from_config(
        config.get_section(
            config.config_ini_section,
            {},
        ),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:

        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
            compare_server_default=True,
        )

        with context.begin_transaction():

            context.run_migrations()


# ============================================================
# Entry
# ============================================================

if context.is_offline_mode():

    run_migrations_offline()

else:

    run_migrations_online()


if __name__ == "__main__":
    pass