#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: state.py
# @created time: 2026-07-30 09:15:13 星期四
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from __future__ import annotations

from dataclasses import dataclass


@dataclass(
    frozen=True,
    slots=True,
)
class ResponseState:
    """
    系统状态定义。

    负责：

        - 状态编码
        - 国际化Key
        - 默认消息
        - HTTP状态映射


    不负责：

        - Response生成
        - Exception处理
        - 翻译


    状态码规则
    MMNNNN

    MM:
    模块编号

    NNNN:
    状态编号

    0000-0999:
    HTTP语义预留区
    0400  Bad Request
    0401  Unauthorized
    0403  Forbidden
    0404  Not Found
    0422  Validation
    0500  Internal Erro

    1000以后:
    模块业务状态
    """

    code: int

    key: str

    http_status: int


if __name__ == "__main__":
    pass