#!/usr/bin/env bash
set -Eeuo pipefail

APP_USER="${APP_USER:-app}"
APP_UID="${APP_UID:-1000}"
APP_GID="${APP_GID:-1000}"

# 应用日志目录
LOG_DIR="${LOG_DIR:-/var/log/py_base}"

# 创建日志目录
mkdir -p "${LOG_DIR}"

# 修正目录及已有日志文件权限
chown -R "${APP_UID}:${APP_GID}" "${LOG_DIR}"
chmod -R u+rwX,g+rwX "${LOG_DIR}"

# 检查启动命令
if [ "$#" -eq 0 ]; then
    echo "Error: no application command specified" >&2
    exit 1
fi

# 降权运行应用
exec gosu "${APP_USER}" "$@"
