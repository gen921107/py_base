
#!/usr/bin/env bash
set -Eeuo pipefail

#########################################################################
# py_base 部署入口
#
# 1. 根据 env_demo 创建 /etc/py_base/.env
#    sudo mkdir -p /etc/py_base && sudo cp config/env_demo /etc/py_base/.env
#
# 2. 使用 root 用户执行：
#    sudo bash deploy.sh
#########################################################################

# ------------------------------------------------------------
# 项目路径
# ------------------------------------------------------------

readonly DEPLOY_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
readonly LIB_DIR="${DEPLOY_DIR}/lib"

# ------------------------------------------------------------
# 加载公共库
# ------------------------------------------------------------

source "${LIB_DIR}/common.sh"

# ------------------------------------------------------------
# 项目配置
# ------------------------------------------------------------

readonly HOST_CONFIG_DIR="/etc/py_base"
readonly HOST_ENV_PATH="${HOST_CONFIG_DIR}/.env"

readonly HOST_LOG_DIR="/var/log/py_base"

readonly DEPLOY_ENV_PATH="${DEPLOY_DIR}/.env"
readonly COMPOSE_FILE="$DEPLOY_DIR/docker-compose.yml"
readonly INSTALL_SCRIPT="${DEPLOY_DIR}/install_docker.sh"
readonly UP_SCRIPT="$DEPLOY_DIR/docker-compose-up.sh"

# ------------------------------------------------------------
# 错误处理
# ------------------------------------------------------------

setup_error_trap "部署"

# ------------------------------------------------------------
# 基础检查
# ------------------------------------------------------------

require_root

log "开始部署 py_base..."

[[ -d "$HOST_CONFIG_DIR" ]] || die \
    "配置目录不存在：${HOST_CONFIG_DIR}
请先创建配置目录，并根据 env_demo 准备配置文件。"

[[ -f "$HOST_ENV_PATH" ]] || die \
    "环境文件不存在：${HOST_ENV_PATH}
请先根据 env_demo 创建环境配置文件。"

[[ -r "$HOST_ENV_PATH" ]] || die \
    "环境文件不可读取：${HOST_ENV_PATH}"

[[ -f "$COMPOSE_FILE" ]] || die \
    "Compose 文件不存在：$COMPOSE_FILE"

[[ -f "$INSTALL_SCRIPT" ]] || die \
    "Docker 安装脚本不存在：$INSTALL_SCRIPT"

[[ -f "$UP_SCRIPT" ]] || die \
    "服务启动脚本不存在：$UP_SCRIPT"

# ------------------------------------------------------------
# Compose 环境文件
# ------------------------------------------------------------

log "准备 Compose 环境文件..."

if [[ -e "$DEPLOY_ENV_PATH" && ! -L "$DEPLOY_ENV_PATH" ]]; then
    die "目标文件已存在且不是软链接：${DEPLOY_ENV_PATH}"
fi

ln -sfn "$HOST_ENV_PATH" "$DEPLOY_ENV_PATH"

[[ -f "$DEPLOY_ENV_PATH" ]] || die \
    "Compose 环境文件链接无效：${DEPLOY_ENV_PATH}"

log "Compose 环境文件准备完成。"

# ------------------------------------------------------------
# 检查 Docker 环境
# ------------------------------------------------------------

log "检查 Docker 环境..."

if command -v docker >/dev/null 2>&1 \
    && docker info >/dev/null 2>&1 \
    && docker compose version >/dev/null 2>&1; then

    log "Docker CLI、Engine 和 Compose V2 均已可用，跳过安装。"

else
    log "Docker 环境不可用，执行安装脚本..."

    bash "${INSTALL_SCRIPT}"

fi

# ------------------------------------------------------------
# 准备日志目录
# ------------------------------------------------------------

log "准备日志目录..."

mkdir -p \
    "${HOST_LOG_DIR}/web" \
    "${HOST_LOG_DIR}/scheduler" \
    "${HOST_LOG_DIR}/nginx"

log "日志目录准备完成：${HOST_LOG_DIR}"

# ------------------------------------------------------------
# 校验 Compose 配置
# ------------------------------------------------------------

log "检查 Docker Compose 配置..."

cd "${DEPLOY_DIR}"

docker compose config --quiet

log "Docker Compose 配置校验通过。"

# ------------------------------------------------------------
# 构建并启动服务
# ------------------------------------------------------------

log "开始构建并启动服务..."

docker compose up -d --build

# ------------------------------------------------------------
# 查看服务状态
# ------------------------------------------------------------

log "当前服务状态："

docker compose ps

log "====================== deploy done ======================"
