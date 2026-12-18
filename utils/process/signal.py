#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: signal_handler.py
# @created time: 2026-12-11 14:03:16 星期五
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc


import asyncio
import platform
import signal
import threading


class SignalHandler:

    def __init__(self):
        self._stop_event = threading.Event()
        self._async_event = None
        self._loop = None
        self._previous_handlers = {}
        self._installed = False

    @property
    def exit(self) -> bool:
        """是否已经收到退出信号"""
        return self._stop_event.is_set()

    def install(self):
        """注册进程退出信号，必须在主线程调用"""
        if self._installed:
            return

        signals = [signal.SIGINT, signal.SIGTERM]

        if platform.system() != "Windows":
            signals.append(signal.SIGHUP)

        for sig in signals:
            self._previous_handlers[sig] = signal.getsignal(sig)
            signal.signal(sig, self._close)

        self._installed = True

    def uninstall(self):
        """恢复之前的信号处理器"""
        if not self._installed:
            return

        for sig, handler in self._previous_handlers.items():
            signal.signal(sig, handler)

        self._previous_handlers.clear()
        self._installed = False

    def _close(self, signum, frame):
        """同步信号回调"""
        self._stop_event.set()

        if self._loop is not None and self._async_event is not None:
            if not self._loop.is_closed():
                self._loop.call_soon_threadsafe(
                    self._async_event.set
                )

    def stop(self):
        """主动请求退出"""
        self._close(None, None)

    def scan_iter(self, data):
        """收到退出信号后停止迭代"""
        for item in data:
            if self.exit:
                break
            yield item

    async def wait(self):
        """异步等待退出信号"""
        loop = asyncio.get_running_loop()

        if self._loop is not None and self._loop is not loop:
            raise RuntimeError("SignalHandler cannot be shared across event loops")

        if self._async_event is None:
            self._loop = loop
            self._async_event = asyncio.Event()

        if self.exit:
            self._async_event.set()

        await self._async_event.wait()

    async def asleep(self, timeout):
        """等待指定时间，收到退出信号则提前结束"""
        try:
            await asyncio.wait_for(
                self.wait(),
                timeout=timeout
            )
            return True
        except TimeoutError:
            return False



if __name__ == "__main__":
    pass