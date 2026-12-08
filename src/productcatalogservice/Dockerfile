FROM python:3.12-slim

ARG SERVICE_NAME="Product Catalog Service"
LABEL org.opencontainers.image.title="${SERVICE_NAME}" \
      org.opencontainers.image.description="Minimal BuildPiper QA web page for productcatalogservice"

ENV SERVICE_NAME="${SERVICE_NAME}" \
    PORT="8080" \
    PYTHONDONTWRITEBYTECODE="1" \
    PYTHONUNBUFFERED="1"

WORKDIR /app
COPY main.py /app/main.py

RUN useradd --system --uid 10001 --no-create-home appuser
USER 10001:10001

EXPOSE 8080
CMD ["python", "/app/main.py"]
