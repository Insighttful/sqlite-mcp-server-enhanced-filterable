FROM python:3.13-alpine AS builder

WORKDIR /app

RUN apk add --no-cache gcc musl-dev linux-headers && \
    pip install --upgrade pip uv

COPY pyproject.toml requirements.txt uv.lock* ./

RUN uv pip install --python /usr/local/bin/python -r requirements.txt


FROM python:3.13-alpine

WORKDIR /app

RUN apk add --no-cache libffi

COPY --from=builder /usr/local/lib/python3.13/site-packages /usr/local/lib/python3.13/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

COPY . .

RUN pip install --no-deps -e .

EXPOSE 8000

ENTRYPOINT ["python", "-m", "mcp_server_sqlite"]
