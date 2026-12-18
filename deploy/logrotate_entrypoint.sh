#!/usr/bin/env sh
set -eu

LOGROTATE_CONFIG="/etc/logrotate.conf"
LOGROTATE_STATE="/var/lib/logrotate/status"
LOGROTATE_INTERVAL="${LOGROTATE_INTERVAL:-3600}"

echo "[INFO] Logrotate starting..."
echo "[INFO] Config: ${LOGROTATE_CONFIG}"
echo "[INFO] State: ${LOGROTATE_STATE}"
echo "[INFO] Interval: ${LOGROTATE_INTERVAL}s"

while true; do
    echo "[INFO] Running logrotate..."

    if logrotate -v -s "${LOGROTATE_STATE}" "${LOGROTATE_CONFIG}"; then
        echo "[INFO] Logrotate completed."
    else
        status=$?
        echo "[ERROR] Logrotate failed with exit code ${status}."
    fi

    sleep "${LOGROTATE_INTERVAL}"
done