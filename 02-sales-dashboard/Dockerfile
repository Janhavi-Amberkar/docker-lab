# ---- Stage 1: builder (installs the Python packages) ----
FROM python:3.12-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# ---- Stage 2: final small image (multi-stage build) ----
FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /install /usr/local
COPY app.py .
COPY data ./data

# Run as a normal user, not root (good practice)
RUN useradd -m appuser
USER appuser

EXPOSE 5000
CMD ["python", "app.py"]
