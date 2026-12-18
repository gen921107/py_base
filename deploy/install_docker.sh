#!/usr/bin/env bash
set -Eeuo pipefail

# ============================================================
# Docker Engine + Docker Compose V2 安装与检查脚本
#
# 支持系统：
#   Debian / Ubuntu
#   CentOS / CentOS Stream / RHEL / Rocky Linux / AlmaLinux / Oracle Linux
#
# 支持架构：
#   x86_64 / amd64
#   aarch64 / arm64
#
# 设计原则：
#   1. Docker CLI、Docker Engine、Compose V2 分组件检查。
#   2. 已可用的组件不重复安装。
#   3. 只有确实需要安装软件包时，才准备依赖和 Docker 软件源。
#   4. Docker Desktop + WSL 使用外部 Engine，不在 WSL 内安装第二套 dockerd。
#   5. 不删除 Docker 数据、镜像、容器、卷或已有 daemon.json。
#   6. daemon.json 已存在时不修改；不存在时才尝试创建镜像加速配置。
#
# 镜像加速配置：
#   默认地址：
#     https://docker.m.daocloud.io
#     https://mirror.ccs.tencentyun.com
#
#   自定义地址（多个地址使用逗号分隔）：
#     DOCKER_REGISTRY_MIRRORS="https://mirror.example.com" sudo -E bash install_docker.sh
#
#   显式设置为空字符串表示不配置镜像加速：
#     DOCKER_REGISTRY_MIRRORS="" sudo -E bash install_docker.sh
#
# 执行：
#   sudo bash install_docker.sh
# ============================================================

# ------------------------------------------------------------
# 全局配置
# ------------------------------------------------------------

readonly DOCKER_DIR="/etc/docker"
readonly DAEMON_FILE="${DOCKER_DIR}/daemon.json"
readonly APT_DOCKER_SOURCE="/etc/apt/sources.list.d/docker.sources"
readonly APT_DOCKER_KEY="/etc/apt/keyrings/docker.asc"
readonly RHEL_DOCKER_REPO="/etc/yum.repos.d/docker-ce.repo"

readonly DEFAULT_DOCKER_REGISTRY_MIRRORS="https://docker.m.daocloud.io,https://mirror.ccs.tencentyun.com"

readonly DEPLOY_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
readonly COMMON_LIB="$DEPLOY_DIR/lib/common.sh"

DOCKER_REGISTRY_MIRRORS_SPECIFIED=false
if [[ -n "${DOCKER_REGISTRY_MIRRORS+x}" ]]; then
    DOCKER_REGISTRY_MIRRORS_SPECIFIED=true
    DOCKER_REGISTRY_MIRRORS="${DOCKER_REGISTRY_MIRRORS}"
else
    DOCKER_REGISTRY_MIRRORS="${DEFAULT_DOCKER_REGISTRY_MIRRORS}"
fi

OS_FAMILY=""
OS_ID=""
OS_VERSION=""
OS_CODENAME=""
ARCH=""
PKG_MANAGER=""

# 本次执行是否已准备好包管理器和软件源
PACKAGE_INSTALLATION_READY=false

# 本次执行是否创建了 daemon.json
DAEMON_CONFIG_CREATED=false

# ------------------------------------------------------------
# 加载通用库
# ------------------------------------------------------------

readonly DEPLOY_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
readonly COMMON_LIB="$DEPLOY_DIR/lib/common.sh"

[[ -f "$COMMON_LIB" ]] || {
    printf '[ERROR] 通用公共库不存在：%s\n' "$COMMON_LIB" >&2
    exit 1
}

source "$COMMON_LIB"

setup_error_trap "Docker 安装"

# ------------------------------------------------------------
# 基础判断
# ------------------------------------------------------------

is_wsl() {
    [[ -n "${WSL_DISTRO_NAME:-}" ]] \
        || grep -qiE 'microsoft|wsl' /proc/version 2>/dev/null
}

has_docker_cli() {
    command -v docker >/dev/null 2>&1
}

has_dockerd() {
    command -v dockerd >/dev/null 2>&1
}

has_engine_api() {
    has_docker_cli && docker info >/dev/null 2>&1
}

has_compose_v2() {
    has_docker_cli && docker compose version >/dev/null 2>&1
}

# ------------------------------------------------------------
# Root 检查
# ------------------------------------------------------------

check_root() {
    if [[ "${EUID}" -eq 0 ]]; then
        return 0
    fi

    if ! command -v sudo >/dev/null 2>&1; then
        die "当前不是 root 用户，且未安装 sudo"
    fi

    log "需要 root 权限，正在提权"

    if [[ "$DOCKER_REGISTRY_MIRRORS_SPECIFIED" == true ]]; then
        exec sudo --preserve-env=DOCKER_REGISTRY_MIRRORS bash "$0" "$@"
    else
        exec sudo bash "$0" "$@"
    fi
}

# ------------------------------------------------------------
# 系统检查
# ------------------------------------------------------------

check_system() {
    [[ -f /etc/os-release ]] || die "无法识别当前系统：缺少 /etc/os-release"

    # shellcheck disable=SC1091
    source /etc/os-release

    OS_ID="${ID:-unknown}"
    OS_VERSION="${VERSION_ID:-}"
    OS_CODENAME="${VERSION_CODENAME:-}"
    ARCH="$(uname -m)"

    case "${ARCH}" in
        x86_64|amd64)
            ARCH="x86_64"
            ;;
        aarch64|arm64)
            ARCH="aarch64"
            ;;
        *)
            die "暂不支持当前架构：${ARCH}"
            ;;
    esac

    case "${OS_ID}" in
        debian|ubuntu)
            OS_FAMILY="debian"
            PKG_MANAGER="apt-get"

            if [[ -z "${OS_CODENAME}" ]]; then
                die "无法获取系统版本代号 VERSION_CODENAME"
            fi
            ;;
        centos|rhel|rocky|almalinux|ol|fedora)
            OS_FAMILY="rhel"

            if command -v dnf >/dev/null 2>&1; then
                PKG_MANAGER="dnf"
            elif command -v yum >/dev/null 2>&1; then
                PKG_MANAGER="yum"
            else
                die "未找到 dnf 或 yum"
            fi
            ;;
        *)
            if [[ "${ID_LIKE:-}" =~ (rhel|fedora|centos) ]]; then
                OS_FAMILY="rhel"

                if command -v dnf >/dev/null 2>&1; then
                    PKG_MANAGER="dnf"
                elif command -v yum >/dev/null 2>&1; then
                    PKG_MANAGER="yum"
                else
                    die "未找到 dnf 或 yum"
                fi
            else
                die "暂不支持当前系统：${OS_ID}"
            fi
            ;;
    esac

    log "系统：${PRETTY_NAME:-${OS_ID} ${OS_VERSION}}"
    log "系统类型：${OS_FAMILY}"
    log "架构：${ARCH}"
    log "包管理器：${PKG_MANAGER}"

    if is_wsl; then
        log "运行环境：WSL"
    fi
}

# ------------------------------------------------------------
# Docker 软件源检测
# ------------------------------------------------------------

docker_repository_exists() {
    case "${OS_FAMILY}" in
        debian)
            grep -RqsE \
                'download\.docker\.com|mirrors\.tuna\.tsinghua\.edu\.cn/docker-ce|mirrors\.aliyun\.com/docker-ce' \
                /etc/apt/sources.list \
                /etc/apt/sources.list.d 2>/dev/null
            ;;
        rhel)
            grep -RqsE \
                'download\.docker\.com|mirrors\.tuna\.tsinghua\.edu\.cn/docker-ce|mirrors\.aliyun\.com/docker-ce' \
                /etc/yum.repos.d 2>/dev/null
            ;;
        *)
            return 1
            ;;
    esac
}

# ------------------------------------------------------------
# 安装基础依赖
# ------------------------------------------------------------

install_dependencies() {
    log "安装 Docker 安装所需基础依赖"

    case "${OS_FAMILY}" in
        debian)
            apt-get update
            apt-get install -y ca-certificates curl gnupg
            ;;
        rhel)
            "${PKG_MANAGER}" install -y ca-certificates curl gnupg2
            ;;
        *)
            die "不支持的系统类型：${OS_FAMILY}"
            ;;
    esac
}

# ------------------------------------------------------------
# Debian / Ubuntu 配置 Docker 仓库
# ------------------------------------------------------------

configure_debian_repository() {
    log "配置 Debian / Ubuntu Docker 软件仓库"

    local repo_url=""
    local tmp_key
    local tmp_source
    local candidate
    local candidates=(
        "https://mirrors.tuna.tsinghua.edu.cn/docker-ce/linux/${OS_ID}"
        "https://mirrors.aliyun.com/docker-ce/linux/${OS_ID}"
        "https://download.docker.com/linux/${OS_ID}"
    )

    install -d -m 0755 /etc/apt/keyrings
    tmp_key="$(mktemp)"
    tmp_source="$(mktemp /etc/apt/sources.list.d/docker-ce-XXXXXX.sources)"

    # 不覆盖用户已有的 canonical key/source 文件。
    if [[ -e "${APT_DOCKER_SOURCE}" || -e "${APT_DOCKER_KEY}" ]]; then
        rm -f "${tmp_key}" "${tmp_source}"
        die "检测到 ${APT_DOCKER_SOURCE} 或 ${APT_DOCKER_KEY} 已存在，但未识别到有效 Docker 仓库。请先检查并处理现有配置，脚本不会覆盖它们。"
    fi

    for candidate in "${candidates[@]}"; do
        log "尝试 Docker 仓库：${candidate}"

        if ! curl -fsSL --connect-timeout 10 --max-time 30 \
            "${candidate}/gpg" -o "${tmp_key}"; then
            warn "GPG 密钥下载失败：${candidate}"
            continue
        fi

        repo_url="${candidate}"

        cat > "${tmp_source}" <<EOF
Types: deb
URIs: ${repo_url}
Suites: ${OS_CODENAME}
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: ${APT_DOCKER_KEY}
EOF

        # 临时安装 key 以验证仓库；失败后恢复现场。
        install -m 0644 "${tmp_key}" "${APT_DOCKER_KEY}"

        if apt-get update; then
            install -m 0644 "${tmp_source}" "${APT_DOCKER_SOURCE}"
            rm -f "${tmp_key}" "${tmp_source}"
            log "Docker 软件仓库配置成功：${repo_url}"
            return 0
        fi

        warn "Docker 仓库更新失败：${repo_url}"
        rm -f "${APT_DOCKER_KEY}"
        : > "${tmp_key}"
        : > "${tmp_source}"
    done

    rm -f "${tmp_key}" "${tmp_source}" "${APT_DOCKER_KEY}"
    die "所有 Docker 软件仓库均不可用（TUNA、阿里云、官方）"
}

# ------------------------------------------------------------
# CentOS / RHEL 配置 Docker 仓库
# ------------------------------------------------------------

configure_rhel_repository() {
    log "配置 CentOS / RHEL Docker 软件仓库"

    local tmp_repo
    local candidate
    local repo_urls=(
        "https://mirrors.tuna.tsinghua.edu.cn/docker-ce/linux/centos/docker-ce.repo"
        "https://mirrors.aliyun.com/docker-ce/linux/centos/docker-ce.repo"
        "https://download.docker.com/linux/centos/docker-ce.repo"
    )

    if [[ -e "${RHEL_DOCKER_REPO}" ]]; then
        die "检测到 ${RHEL_DOCKER_REPO} 已存在，但未识别到 Docker 仓库配置。脚本不会覆盖该文件，请先检查。"
    fi

    install -d -m 0755 /etc/yum.repos.d
    tmp_repo="$(mktemp)"

    for candidate in "${repo_urls[@]}"; do
        log "尝试 Docker 仓库：${candidate}"

        if ! curl -fsSL --connect-timeout 10 --max-time 30 \
            "${candidate}" -o "${tmp_repo}"; then
            warn "Docker 仓库文件下载失败：${candidate}"
            continue
        fi

        if [[ ! -s "${tmp_repo}" ]]; then
            warn "Docker 仓库文件为空：${candidate}"
            continue
        fi

        install -m 0644 "${tmp_repo}" "${RHEL_DOCKER_REPO}"

        if "${PKG_MANAGER}" makecache; then
            rm -f "${tmp_repo}"
            log "Docker 软件仓库配置成功：${candidate}"
            return 0
        fi

        warn "Docker 仓库缓存更新失败：${candidate}"
        rm -f "${RHEL_DOCKER_REPO}"
        : > "${tmp_repo}"
    done

    rm -f "${tmp_repo}"
    die "所有 Docker 软件仓库均不可用（TUNA、阿里云、官方）"
}

# ------------------------------------------------------------
# 准备包管理器与 Docker 软件源
# ------------------------------------------------------------

prepare_package_installation() {
    if [[ "${PACKAGE_INSTALLATION_READY}" == true ]]; then
        return 0
    fi

    log "准备软件包安装环境"

    install_dependencies

    if docker_repository_exists; then
        log "检测到已有 Docker 软件源，跳过仓库创建"
        warn "已有软件源的可用性由包管理器安装步骤验证；脚本不会自动删除或覆盖旧源。"
    else
        case "${OS_FAMILY}" in
            debian)
                configure_debian_repository
                ;;
            rhel)
                configure_rhel_repository
                ;;
        esac
    fi

    PACKAGE_INSTALLATION_READY=true
}

# ------------------------------------------------------------
# 安装 Docker CLI
# ------------------------------------------------------------

install_docker_cli() {
    log "检查 Docker CLI"

    if has_docker_cli; then
        log "Docker CLI 已安装：$(docker --version)"
        return 0
    fi

    # Docker Desktop 的 CLI 应由 WSL Integration 提供。
    # 在 WSL 中擅自安装 Linux Docker CLI/Engine 容易造成双套环境。
    if is_wsl; then
        die "当前 WSL 环境未检测到 docker 命令。
如果使用 Docker Desktop，请启动 Docker Desktop，并在 Settings -> Resources -> WSL Integration 中启用当前发行版。
脚本不会在 WSL 中擅自安装第二套 Docker 环境。"
    fi

    log "Docker CLI 不存在，准备安装"
    prepare_package_installation

    case "${OS_FAMILY}" in
        debian)
            apt-get install -y docker-ce-cli
            ;;
        rhel)
            "${PKG_MANAGER}" install -y docker-ce-cli
            ;;
    esac

    has_docker_cli || die "Docker CLI 安装失败"
    log "Docker CLI 安装成功：$(docker --version)"
}

# ------------------------------------------------------------
# 启动已有 Docker 服务
# ------------------------------------------------------------

start_docker_service() {
    log "检查 Docker 服务"

    if ! has_dockerd; then
        log "当前系统没有本地 dockerd，跳过本机 Docker 服务管理"
        return 0
    fi

    if ! command -v systemctl >/dev/null 2>&1 \
        || [[ ! -d /run/systemd/system ]]; then
        if has_engine_api; then
            log "Docker Engine API 已可用，当前环境不使用 systemd"
            return 0
        fi

        warn "检测到 dockerd，但 systemd 不可用，无法由脚本自动管理 Docker 服务"
        return 1
    fi

    if ! systemctl list-unit-files docker.service --no-legend 2>/dev/null \
        | grep -q '^docker\.service'; then
        warn "未检测到 docker.service"
        return 1
    fi

    if systemctl is-active --quiet docker; then
        if [[ "${DAEMON_CONFIG_CREATED}" == true ]]; then
            log "daemon.json 为本次新建，重启 Docker 服务以加载配置"
            systemctl restart docker
        else
            log "Docker 服务已启动"
        fi
    else
        log "启动 Docker 服务"
        systemctl enable --now docker
    fi

    systemctl is-active --quiet docker \
        || die "Docker 服务启动失败"

    log "Docker 服务运行正常"
}

# ------------------------------------------------------------
# 安装 / 检查 Docker Engine
# ------------------------------------------------------------

install_docker_engine() {
    log "检查 Docker Engine"

    if has_engine_api; then
        log "Docker Engine API 已正常连接，跳过 Engine 安装"
        return 0
    fi

    # WSL + Docker Desktop 使用外部 daemon。
    # 有 CLI 但 API 不通时，要求用户修复 Desktop/Integration，
    # 不在 WSL 内再安装 dockerd。
    if is_wsl && ! has_dockerd; then
        die "检测到 WSL 环境，但 Docker Engine API 当前不可连接。
请启动 Docker Desktop，并确认已启用当前 WSL 发行版的 Integration。
脚本不会在 WSL 中安装第二套 Docker Engine。"
    fi

    # 有 dockerd 代表本机 Engine 软件已经存在。
    # 优先尝试启动，不通过重新安装覆盖现有安装。
    if has_dockerd; then
        log "检测到已有 dockerd，尝试启动现有 Docker 服务"

        if start_docker_service && has_engine_api; then
            log "已有 Docker Engine 已成功启动"
            return 0
        fi

        die "检测到本机 dockerd，但 Docker Engine API 仍不可用。
为避免覆盖现有 Docker 安装，脚本不会自动重新安装 Engine。
请检查 systemctl status docker 和 journalctl -u docker。"
    fi

    log "本机 Docker Engine 不存在，准备安装"
    prepare_package_installation

    case "${OS_FAMILY}" in
        debian)
            apt-get install -y \
                docker-ce \
                containerd.io \
                docker-buildx-plugin
            ;;
        rhel)
            "${PKG_MANAGER}" install -y \
                docker-ce \
                containerd.io \
                docker-buildx-plugin
            ;;
        *)
            die "不支持的系统类型：${OS_FAMILY}"
            ;;
    esac

    has_dockerd || die "Docker Engine 安装失败：未找到 dockerd"

    log "Docker Engine 软件包安装成功"
}

# ------------------------------------------------------------
# 安装 / 检查 Docker Compose V2
# ------------------------------------------------------------

install_docker_compose() {
    log "检查 Docker Compose V2"

    if has_compose_v2; then
        log "Docker Compose V2 已安装：$(docker compose version)"
        return 0
    fi

    if ! has_docker_cli; then
        die "Docker CLI 不存在，无法安装 Docker Compose V2"
    fi

    log "Docker Compose V2 不可用，准备安装"
    prepare_package_installation

    case "${OS_FAMILY}" in
        debian)
            apt-get install -y docker-compose-plugin
            ;;
        rhel)
            "${PKG_MANAGER}" install -y docker-compose-plugin
            ;;
        *)
            die "不支持的系统类型：${OS_FAMILY}"
            ;;
    esac

    has_compose_v2 || die "Docker Compose V2 安装失败"
    log "Docker Compose V2 安装成功：$(docker compose version)"
}

# ------------------------------------------------------------
# 配置 Docker 镜像加速
# ------------------------------------------------------------

configure_registry_mirrors() {
    local mirrors=()
    local valid_mirrors=()
    local mirror
    local http_code
    local tmp_file
    local i

    # 已存在 daemon.json：绝不修改
    if [[ -e "${DAEMON_FILE}" ]]; then
        log "检测到 ${DAEMON_FILE} 已存在，保留现有配置，不做修改"

        if [[ "${DOCKER_REGISTRY_MIRRORS_SPECIFIED}" == true \
            && -n "${DOCKER_REGISTRY_MIRRORS}" ]]; then
            warn "如需使用自定义镜像加速地址，请手动合并到 daemon.json 的 registry-mirrors 字段："
            warn "${DOCKER_REGISTRY_MIRRORS}"
        fi

        return 0
    fi

    if [[ -z "${DOCKER_REGISTRY_MIRRORS}" ]]; then
        log "未指定 Docker Hub 镜像加速地址，跳过 daemon.json 创建"
        return 0
    fi

    IFS=',' read -r -a mirrors <<< "${DOCKER_REGISTRY_MIRRORS}"

    for mirror in "${mirrors[@]}"; do
        # 去除首尾空白及末尾斜杠
        mirror="${mirror#"${mirror%%[![:space:]]*}"}"
        mirror="${mirror%"${mirror##*[![:space:]]}"}"
        mirror="${mirror%/}"

        [[ -z "${mirror}" ]] && continue

        # 避免将未经转义的特殊字符写入 JSON
        if [[ ! "${mirror}" =~ ^https?://[A-Za-z0-9._:/-]+$ ]]; then
            warn "镜像地址格式不合法，跳过：${mirror}"
            continue
        fi

        http_code="$(curl -sS -o /dev/null \
            --connect-timeout 5 \
            --max-time 10 \
            -w '%{http_code}' \
            "${mirror}/v2/" 2>/dev/null)" || http_code="000"

        if [[ "${http_code}" == "200" || "${http_code}" == "401" ]]; then
            valid_mirrors+=("${mirror}")
            log "镜像地址可用：${mirror}"
        else
            warn "镜像地址不可用：${mirror}（HTTP ${http_code}）"
        fi
    done

    if [[ "${#valid_mirrors[@]}" -eq 0 ]]; then
        warn "没有检测到可用的 Docker Hub 镜像加速地址，不创建 daemon.json"
        return 0
    fi

    install -d -m 0755 "${DOCKER_DIR}"
    tmp_file="$(mktemp "${DOCKER_DIR}/daemon.json.XXXXXX")"

    {
        printf '{\n'
        printf '    "registry-mirrors": [\n'

        for i in "${!valid_mirrors[@]}"; do
            if (( i < ${#valid_mirrors[@]} - 1 )); then
                printf '        "%s",\n' "${valid_mirrors[$i]}"
            else
                printf '        "%s"\n' "${valid_mirrors[$i]}"
            fi
        done

        printf '    ],\n'
        printf '    "features": {\n'
        printf '        "buildkit": true\n'
        printf '    }\n'
        printf '}\n'
    } > "${tmp_file}"

    chmod 0644 "${tmp_file}"

    # 使用硬链接，避免覆盖并发创建或已有的 daemon.json
    if ! ln "${tmp_file}" "${DAEMON_FILE}" 2>/dev/null; then
        rm -f "${tmp_file}"
        warn "daemon.json 已被其他进程创建，保留现有文件"
        return 0
    fi

    rm -f "${tmp_file}"

    DAEMON_CONFIG_CREATED=true
    log "Docker 镜像加速配置创建成功：${DAEMON_FILE}"
}

# ------------------------------------------------------------
# 验证安装
# ------------------------------------------------------------

verify_installation() {
    echo
    log "验证 Docker 组件"

    if has_docker_cli; then
        docker --version
    else
        die "Docker CLI 不可用"
    fi

    if has_engine_api; then
        log "Docker Engine API：正常"
    else
        die "Docker Engine API：不可用"
    fi

    if has_compose_v2; then
        docker compose version
    else
        die "Docker Compose V2：不可用"
    fi

    echo
    log "Docker 镜像加速配置"

    if [[ -f "${DAEMON_FILE}" ]]; then
        cat "${DAEMON_FILE}"
    else
        log "未创建 daemon.json"
    fi

    echo
    log "Docker 服务状态"

    if command -v systemctl >/dev/null 2>&1 \
        && [[ -d /run/systemd/system ]] \
        && has_dockerd; then
        systemctl is-active docker 2>/dev/null || true
    elif has_engine_api; then
        log "Docker Engine 通过当前 Docker context/API 可用"
    else
        warn "无法读取本机 Docker 服务状态"
    fi
}

# ------------------------------------------------------------
# 主流程
# ------------------------------------------------------------

main() {
    echo
    log "=========================================="
    log "Docker Engine + Compose V2 安装程序"
    log "=========================================="
    echo

    check_root "$@"
    check_system

    # 1. Docker CLI：独立检查，缺失才安装
    install_docker_cli

    # 2. Docker Engine：先检查 API，再尝试启动已有服务，最后才安装
    install_docker_engine

    # 3. Compose V2：独立检查，缺失才安装插件
    install_docker_compose

    # 4. 只有本机存在 dockerd，才管理本机 daemon 配置。
    #    Docker Desktop + WSL 的 daemon 配置由 Docker Desktop 管理。
    if has_dockerd; then
        configure_registry_mirrors
        start_docker_service
    else
        log "当前未检测到本机 dockerd，跳过本机 daemon.json 和 systemd 服务配置"
    fi

    # 5. 最终统一验证
    verify_installation

    echo
    log "=========================================="
    log "Docker 环境检查及配置完成"
    log "=========================================="
}

main "$@"
