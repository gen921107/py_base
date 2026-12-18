#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: base.py
# @created time: 2026-07-14 22:22:39 星期二
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from pydantic import BaseModel
from pydantic import ConfigDict


class BaseConfig(BaseModel):

    model_config = ConfigDict(
        extra="ignore",
        validate_assignment=True,
        frozen=False,
        use_enum_values=False,
    )


if __name__ == "__main__":
    pass