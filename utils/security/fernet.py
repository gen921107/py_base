#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: fernet.py
# @created time: 2026-08-05 11:29:42 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

from cryptography.fernet import Fernet


class FernetCrypto:
    """
    AES + 防篡改
    """

    def __init__(
        self,
        key: str,
    ):
        self._fernet = Fernet(
            key.encode()
        )


    def encrypt(
        self,
        value: str,
    ) -> str:
        return (
            self._fernet
            .encrypt(
                value.encode()
            )
            .decode()
        )


    def decrypt(
        self,
        value: str,
    ) -> str:
        return (
            self._fernet
            .decrypt(
                value.encode()
            )
            .decode()
        )


if __name__ == "__main__":
    pass