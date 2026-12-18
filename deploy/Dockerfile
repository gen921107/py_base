
FROM python:3.12-slim-bookworm

# --------------------------------------------------
# Environment
# --------------------------------------------------
ENV TZ=Asia/Shanghai \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# --------------------------------------------------
# System dependencies
# --------------------------------------------------
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        ca-certificates \
        tzdata \
        gosu \
    && ln -snf /usr/share/zoneinfo/${TZ} /etc/localtime \
    && echo "${TZ}" > /etc/timezone \
    && rm -rf /var/lib/apt/lists/*

COPY entrypoint.sh /usr/local/bin/entrypoint.sh

RUN chmod +x /usr/local/bin/entrypoint.sh

ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]

# --------------------------------------------------
# Application user
# --------------------------------------------------
ARG APP_UID=1000
ARG APP_GID=1000

RUN groupadd --gid ${APP_GID} app \
    && useradd \
        --uid ${APP_UID} \
        --gid ${APP_GID} \
        --create-home \
        --shell /usr/sbin/nologin \
        app

# --------------------------------------------------
# Python dependencies
# --------------------------------------------------
WORKDIR /tmp/app

COPY requirements.txt ./requirements.txt
# 配置pip源
COPY pip.conf /root/.pip/pip.conf

RUN python -m pip install --upgrade pip \
    && python -m pip install -r requirements.txt \
    && rm -rf /root/.cache/pip

# --------------------------------------------------
# Application
# --------------------------------------------------
WORKDIR /projects/py_base

USER app

# Actual startup command is provided by Docker Compose.
