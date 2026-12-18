#!/usr/bin/env bash
set -Eeuo pipefail

PROJECT_DIR="/projects/py_base"
CIRCUS_CONFIG="${PROJECT_DIR}/deploy/config/circus/scheduler.ini"

cd "${PROJECT_DIR}"

exec circusd --log-level=info "${CIRCUS_CONFIG}"