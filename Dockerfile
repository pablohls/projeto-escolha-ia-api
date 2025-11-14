FROM python:3.11-slim-bullseye

# Configurações básicas
ENV PYTHONUNBUFFERED=1
ENV PATH="/root/.local/bin:$PATH"
ENV PYTHONPATH="/app"
ENV PIP_NO_CACHE_DIR=1
ENV PIP_DISABLE_PIP_VERSION_CHECK=1

# Define diretório de trabalho
WORKDIR /app

# Instala dependências de compilação necessárias para numpy, scipy, scikit-learn
RUN apt-get update -y && apt-get install -y --no-install-recommends \
    curl \
    gcc \
    g++ \
    gfortran \
    libopenblas-dev \
    liblapack-dev \
    && rm -rf /var/lib/apt/lists/*

# Copia dependências do Poetry primeiro (cache de build)
COPY ./poetry.lock ./pyproject.toml /app/

# Instala Poetry e dependências apenas de produção
RUN curl -sSL https://install.python-poetry.org | python3 - \
    && poetry config virtualenvs.create false \
    && poetry install --only main --no-interaction --no-ansi --no-root \
    && apt-get purge -y --auto-remove curl \
    && rm -rf /root/.cache

# Copia o código do backend
COPY ./backend /app/backend

# Copia a pasta de modelos ML
COPY ./ml_models /app/ml_models