# --------------------------------------------------
# 1. Use Python 3.12 to support newer dependencies like contourpy 1.3.3
FROM python:3.12-slim

# --------------------------------------------------
# 2. Set working directory
WORKDIR /app

# --------------------------------------------------
# 3. Install system dependencies if needed (optional but recommended for sklearn/pandas)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# --------------------------------------------------
# 4. Copy and install Python requirements
COPY requirements.txt .

RUN pip install --upgrade pip && \
    pip install \
    --no-cache-dir \
    --default-timeout=300 \
    --retries 10 \
    -r requirements.txt

# --------------------------------------------------
# 5. Copy application folders specifically
# This prevents accidentally copying large virtual envs or local caches
COPY ./api ./api
COPY ./model ./model
COPY ./frontend ./frontend

# --------------------------------------------------
# 6. Expose the port
EXPOSE 8000

# --------------------------------------------------
# 7. Start the application
# Using 'api.main:app' because your structure has main.py inside the /api folder
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]