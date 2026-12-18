#!/usr/bin/env bash
set -Eeuo pipefail

# ============================================================
# Docker Compose 服务重启
# 用法：sudo bash restart.sh
# 只重启已经存在且启用的服务，不创建新容器
# ============================================================

# ------------------------------------------------------------
# 基础路径
# ------------------------------------------------------------

readonly DEPLOY_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
readonly ENV_FILE="/etc/py_base/.env"
readonly COMPOSE_FILE="$DEPLOY_DIR/docker-compose.yml"

# ------------------------------------------------------------
# 加载公共库
# ------------------------------------------------------------

source "$DEPLOY_DIR/lib/cur_common.sh"

setup_error_trap "重启"

# ------------------------------------------------------------
# 基础文件检查
# ------------------------------------------------------------

[[ -f "$ENV_FILE" ]] || die "环境文件不存在：$ENV_FILE"
[[ -r "$ENV_FILE" ]] || die "环境文件不可读取：$ENV_FILE"
[[ -f "$COMPOSE_FILE" ]] || die "Compose 文件不存在：$COMPOSE_FILE"

cd "$DEPLOY_DIR"

# ------------------------------------------------------------
# 安全读取服务开关
# ------------------------------------------------------------

switch_enabled() {
    local key="$1"
    local value

    if ! value="$(get_switch "$ENV_FILE" "$key")"; then
        die "读取服务开关失败：$key，请检查环境文件：$ENV_FILE"
    fi

    [[ "$value" == "1" ]]
}

# ------------------------------------------------------------
# 检查 Docker 环境
# ------------------------------------------------------------

check_docker_requirements

# ------------------------------------------------------------
# 获取启用的服务
# ------------------------------------------------------------

declare -a ENABLED_SERVICES=()
declare -a EXISTING_SERVICES=()
declare -a RESTART_SERVICES=()
declare -a BASE_SERVICES=()

get_enabled_services "$ENV_FILE" ENABLED_SERVICES

# ------------------------------------------------------------
# 检查服务依赖
# ------------------------------------------------------------

if switch_enabled SERVICE_NGINX \
    && ! switch_enabled SERVICE_WEB; then
    die "启用 Nginx 时必须同时启用 Web 服务。"
fi

# ------------------------------------------------------------
# 检查是否有启用的服务
# ------------------------------------------------------------

if [[ ${#ENABLED_SERVICES[@]} -eq 0 ]]; then
    log "没有启用任何服务，结束重启。"
    exit 0
fi

# ------------------------------------------------------------
# 检查 Compose 配置
# ------------------------------------------------------------

log "检查 Docker Compose 配置..."

docker compose config --quiet

log "Docker Compose 配置检查通过。"

# ------------------------------------------------------------
# 获取已经存在的容器
# ------------------------------------------------------------

mapfile -t EXISTING_SERVICES < <(
    docker compose ps -a --services
)

for service in "${ENABLED_SERVICES[@]}"; do
    for existing in "${EXISTING_SERVICES[@]}"; do
        if [[ "$service" == "$existing" ]]; then
            RESTART_SERVICES+=("$service")
            break
        fi
    done
done

if [[ ${#RESTART_SERVICES[@]} -eq 0 ]]; then
    log "没有已存在且启用的服务需要重启。"
    exit 0
fi

log "准备重启的服务：${RESTART_SERVICES[*]}"

# ------------------------------------------------------------
# 拆分基础服务和 Nginx
# ------------------------------------------------------------

for service in "${RESTART_SERVICES[@]}"; do
    [[ "$service" == "nginx" ]] || BASE_SERVICES+=("$service")
done

# ------------------------------------------------------------
# 检查 Nginx 配置
# ------------------------------------------------------------

if [[ " ${RESTART_SERVICES[*]} " == *" nginx "* ]]; then

    if docker compose ps --status running --services nginx \
        | grep -qx nginx; then

        log "检查正在运行的 Nginx 配置..."

        docker compose exec -T nginx nginx -t

        log "Nginx 配置检查通过。"

    else
        warn "Nginx 容器当前未运行，跳过重启前的配置检查。"
    fi
fi

# ------------------------------------------------------------
# 重启基础服务
# ------------------------------------------------------------

if [[ ${#BASE_SERVICES[@]} -gt 0 ]]; then

    log "准备重启基础服务：${BASE_SERVICES[*]}"

    docker compose restart "${BASE_SERVICES[@]}"

    log "基础服务重启完成。"
fi

# ------------------------------------------------------------
# 重启 Nginx
# ------------------------------------------------------------

if [[ " ${RESTART_SERVICES[*]} " == *" nginx "* ]]; then

    log "重启 Nginx 服务..."

    docker compose restart nginx

    log "Nginx 重启完成。"
fi

# ------------------------------------------------------------
# 查看服务状态
# ------------------------------------------------------------

log "当前服务状态："

docker compose ps -a "${RESTART_SERVICES[@]}"

# ------------------------------------------------------------
# 查看最近日志
# ------------------------------------------------------------

log "最近的容器日志："

docker compose logs \
    --tail 20 \
    "${RESTART_SERVICES[@]}" || \
    warn "部分服务日志读取失败。"

log "====================== compose restart done ======================"
