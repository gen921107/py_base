#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: lifespan.py
# @created time: 2026-07-27 20:44:52 星期一
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations


from contextlib import asynccontextmanager

from fastapi import FastAPI

from utils.bootstrap import Bootstrap


@asynccontextmanager
async def lifespan(
    app: FastAPI,
):

    #
    # 初始化基础设施
    #
    Bootstrap.startup()


    #
    # 应用运行期间
    #
    yield


    #
    # 释放基础设施
    #
    await Bootstrap.shutdown()


if __name__ == "__main__":
    pass