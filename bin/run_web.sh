#!/usr/bin/env bash
set -Eeuo pipefail

PROJECT_DIR="/projects/py_base"
CIRCUS_CONFIG="${PROJECT_DIR}/deploy/config/circus/web.ini"

cd "${PROJECT_DIR}"

if ! command -v circusd >/dev/null 2>&1; then
    echo "Error: circusd is not installed" >&2
    exit 1
fi

if [[ ! -f "${CIRCUS_CONFIG}" ]]; then
    echo "Error: Circus config not found: ${CIRCUS_CONFIG}" >&2
    exit 1
fi

# Circus runs in foreground as the container's main process.
exec circusd --log-level=info "${CIRCUS_CONFIG}"
