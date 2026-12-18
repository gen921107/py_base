#!/usr/bin/env bash
set -Eeuo pipefail

# ============================================================
# Docker Compose 服务启动
# 用法：bash docker-compose-up.sh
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

setup_error_trap "启动"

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
# 获取启用和禁用的服务
# ------------------------------------------------------------

declare -a ENABLED_SERVICES=()
declare -a DISABLED_SERVICES=()
declare -a BASE_SERVICES=()

get_enabled_services "$ENV_FILE" ENABLED_SERVICES

for service in web scheduler logrotate nginx; do
    switch_name="SERVICE_${service^^}"

    if switch_enabled "$switch_name"; then
        :
    else
        DISABLED_SERVICES+=("$service")
    fi
done

# ------------------------------------------------------------
# 检查服务依赖
# ------------------------------------------------------------

if switch_enabled SERVICE_NGINX \
    && ! switch_enabled SERVICE_WEB; then
    die "启用 Nginx 时必须同时启用 Web 服务。"
fi

# ------------------------------------------------------------
# 拆分基础服务和代理服务
# ------------------------------------------------------------

for service in "${ENABLED_SERVICES[@]}"; do
    [[ "$service" == "nginx" ]] || BASE_SERVICES+=("$service")
done

# ------------------------------------------------------------
# 检查 Docker Compose 配置
# ------------------------------------------------------------

log "检查 Docker Compose 配置..."

docker compose config --quiet

log "Docker Compose 配置检查通过。"

# ------------------------------------------------------------
# 停止已禁用的服务
# ------------------------------------------------------------

if [[ ${#DISABLED_SERVICES[@]} -gt 0 ]]; then
    log "停止已禁用的服务：${DISABLED_SERVICES[*]}"

    docker compose stop "${DISABLED_SERVICES[@]}"

    log "禁用服务处理完成。"
fi

# ------------------------------------------------------------
# 检查是否有启用的服务
# ------------------------------------------------------------

if [[ ${#ENABLED_SERVICES[@]} -eq 0 ]]; then
    log "没有启用任何服务，结束启动。"
    exit 0
fi

# ------------------------------------------------------------
# 启动基础服务
# ------------------------------------------------------------

if [[ ${#BASE_SERVICES[@]} -gt 0 ]]; then
    log "准备启动基础服务：${BASE_SERVICES[*]}"

    docker compose up -d --build "${BASE_SERVICES[@]}"

    log "基础服务启动命令执行完成。"
fi

# ------------------------------------------------------------
# 检查 Nginx 配置
# ------------------------------------------------------------

if switch_enabled SERVICE_NGINX; then
    log "检查 Nginx 配置..."

    # Nginx 已运行时，直接在现有容器中检查。
    # 避免临时容器与现有 Nginx 争用固定 IP。
    if docker compose ps \
        --status running --services nginx | grep -qx nginx; then

        docker compose exec -T nginx nginx -t

    else
        # Web 已经启动，临时 Nginx 容器可以解析 web 服务名。
        docker compose run \
            --rm \
            --no-deps \
            nginx nginx -t
    fi

    log "Nginx 配置检查通过。"

    # --------------------------------------------------------
    # 启动 Nginx
    # --------------------------------------------------------

    log "启动 Nginx 服务..."

    docker compose up -d --build nginx

    log "Nginx 启动命令执行完成。"
fi

# ------------------------------------------------------------
# 查看服务状态
# ------------------------------------------------------------

log "当前容器状态："

docker compose ps

# ------------------------------------------------------------
# 查看最近日志
# ------------------------------------------------------------

log "最近的容器日志："

docker compose logs \
    --tail 20 \
    "${ENABLED_SERVICES[@]}" || \
    warn "部分服务日志读取失败。"

log "====================== compose up done ======================"
