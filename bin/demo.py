#!/usr/bin/env python
# -*- coding=utf8 -*-
'''
Description: demo
'''
from utils.logging import Logging
from utils.process.signal import SignalHandler


async def main():
    handler = SignalHandler()
    handler.install()
    times = 0

    try:
        while not handler.exit or times < 10:
            Logging.main.info("this is a demo")
            times += 1

            if await handler.asleep(1):
                break

        Logging.main.info("收到退出信号，程序正在退出...")

    except Exception as e:
        handler.uninstall()
        Logging.main.error("程序异常退出: %s", e)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
