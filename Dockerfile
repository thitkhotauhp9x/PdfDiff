FROM python:3.13-alpine

LABEL authors="manhdt"

RUN apk add --no-cache imagemagick ghostscript

WORKDIR /app

COPY pyproject.toml poetry.lock README.md ./
COPY src ./src

RUN pip install --no-cache-dir poetry \
    && poetry build --format wheel \
    && pip install --no-cache-dir dist/*.whl \
    && rm -rf dist

CMD ["python", "-m", "pdfdiff.main"]
