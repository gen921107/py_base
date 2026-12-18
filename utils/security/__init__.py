#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: __init__.py
# @created time: 2026-08-05 16:08:28 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from config import config
from utils.security.fernet import FernetCrypto


class Security:
    fernet = FernetCrypto(config().security.secret)


if __name__ == "__main__":
    pass