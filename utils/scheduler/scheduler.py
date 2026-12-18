#!/usr/bin/env python
# ~*~ encoding=utf-8 ~*~
# @file: scheduler.py
# @created time: 2026-12-16 19:41:12 星期三
# @user: sgs921107
# @mail: 757513128@qq.com
# content: This is desc

import shlex
import subprocess
from pathlib import Path

import yaml
from apscheduler.schedulers.blocking import BlockingScheduler

from utils.logging import Logging


class Scheduler:
    CRON_FIELDS = {
        "year", "month", "day", "week",
        "day_of_week", "hour", "minute", "second",
    }

    INTERVAL_FIELDS = {
        "weeks", "days", "hours", "minutes", "seconds",
    }

    def __init__(
        self,
        work_dir: Path,
        config_file: Path,
    ):
        self.work_dir = Path(work_dir).resolve()
        self.config_file = Path(config_file).resolve()

        self.scheduler = None

    def load_config(self) -> dict:
        with self.config_file.open("r", encoding="utf-8") as file:
            config = yaml.safe_load(file) or {}

        if not isinstance(config, dict):
            raise ValueError("Scheduler config must be a YAML mapping")

        return config

    def get_log_file(self, filename: str) -> str:
        if not isinstance(filename, str) or not filename.startswith("/"):
            raise ValueError(
                f"Task log_file must be an absolute path: {filename}"
            )

        return filename

    def run_task(self, task: dict):
        name = task["name"]
        log_file = self.get_log_file(task["log_file"])

        command = (
            f"{task['command']} "
            f">> {shlex.quote(str(log_file))} 2>&1"
        )

        Logging.main.info("Task [%s] started", name)

        try:
            result = subprocess.run(
                command,
                shell=True,
                executable="/bin/bash",
                cwd=self.work_dir,
                check=False,
                timeout=task.get("timeout"),
            )

            if result.returncode == 0:
                Logging.main.info("Task [%s] completed", name)
            else:
                Logging.main.error(
                    "Task [%s] failed, exit_code=%s",
                    name,
                    result.returncode,
                )

        except subprocess.TimeoutExpired:
            Logging.main.error(
                "Task [%s] timed out, timeout=%s",
                name,
                task.get("timeout"),
            )

        except Exception:
            Logging.main.exception("Task [%s] execution error", name)

    def register_task(self, task: dict, defaults: dict):
        if not isinstance(task, dict):
            raise ValueError("Each task must be a YAML mapping")

        if not task.get("enabled", True):
            return False

        name = task.get("name")
        command = task.get("command")
        log_file = task.get("log_file")
        trigger = task.get("trigger")

        if not name or not command or not log_file or not trigger:
            raise ValueError(
                "Task requires name, command, log_file and trigger"
            )

        options = {
            "id": name,
            "name": name,
            "args": [task],
            "max_instances": task.get(
                "max_instances", defaults.get("max_instances", 1)
            ),
            "misfire_grace_time": task.get(
                "misfire_grace_time",
                defaults.get("misfire_grace_time", 60),
            ),
            "coalesce": task.get(
                "coalesce", defaults.get("coalesce", True)
            ),
        }

        if trigger == "interval":
            trigger_args = {
                key: value
                for key, value in task.items()
                if key in self.INTERVAL_FIELDS
            }

            if not trigger_args or not any(
                value > 0 for value in trigger_args.values()
            ):
                raise ValueError(
                    f"Task [{name}] requires a positive interval"
                )

            self.scheduler.add_job(
                self.run_task,
                "interval",
                **trigger_args,
                **options,
            )

        elif trigger == "cron":
            trigger_args = {
                key: value
                for key, value in task.items()
                if key in self.CRON_FIELDS
            }

            if not trigger_args:
                raise ValueError(
                    f"Task [{name}] requires cron parameters"
                )

            self.scheduler.add_job(
                self.run_task,
                "cron",
                **trigger_args,
                **options,
            )

        else:
            raise ValueError(
                f"Task [{name}] has unsupported trigger: {trigger}"
            )

        return True

    def start(self):
        config = self.load_config()

        timezone = config.get("timezone", "Asia/Shanghai")
        defaults = config.get("defaults", {})
        tasks = config.get("tasks", [])

        if not isinstance(tasks, list):
            raise ValueError("Scheduler tasks must be a YAML list")

        self.scheduler = BlockingScheduler(
            timezone=timezone,
            logger=Logging.main,
        )

        registered = set()
        count = 0

        for task in tasks:
            if not task.get("enabled", True):
                continue

            name = task.get("name")

            if name in registered:
                raise ValueError(f"Duplicate task name: {name}")

            self.register_task(task, defaults)
            registered.add(name)
            count += 1

        Logging.main.info(
            "Starting scheduler, timezone=%s, tasks=%s",
            timezone,
            count,
        )

        try:
            self.scheduler.start()
        except (KeyboardInterrupt, SystemExit):
            Logging.main.info("Stopping scheduler...")
            self.scheduler.shutdown(wait=True)
            Logging.main.info("Scheduler stopped")


if __name__ == "__main__":
    pass