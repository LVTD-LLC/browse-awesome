ARG UV_VERSION=0.11.15

FROM ghcr.io/astral-sh/uv:${UV_VERSION} AS uv

FROM node:24.15.0 AS assets

WORKDIR /app
COPY . .

RUN npm install
RUN npm run build

FROM python:3.14.5

ARG DEPLOYMENT_REVISION=unknown
ENV DEPLOYMENT_REVISION=$DEPLOYMENT_REVISION

WORKDIR /app

ENV UV_PROJECT_ENVIRONMENT=/opt/venv
ENV VIRTUAL_ENV=/opt/venv
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

COPY --from=uv /uv /uvx /bin/
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-dev --no-install-project

COPY . .
RUN chmod +x deployment/entrypoint.sh deployment/readiness.sh
COPY --from=assets /app/frontend/static/ ./frontend/static/

EXPOSE 80

# Startup (database wait, collectstatic, migrations, app import) takes about 90 seconds.
HEALTHCHECK --start-period=300s --start-interval=5s --interval=30s --timeout=10s --retries=10 \
    CMD ["sh", "deployment/readiness.sh"]

CMD ["sh", "deployment/entrypoint.sh"]
