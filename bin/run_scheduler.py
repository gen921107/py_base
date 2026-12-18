#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: scheduler.py
# @created time: 2026-12-16 20:02:03 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc
from os import path
from common.conts import PROJECT_DIR
from utils.scheduler.scheduler import Scheduler


def main():
    scheduler = Scheduler(
        work_dir=PROJECT_DIR,
        config_file=path.join(
            PROJECT_DIR,
            "deploy/config/scheduler/scheduler.yaml"
        ),
    )
    scheduler.start()


if __name__ == "__main__":
    main()