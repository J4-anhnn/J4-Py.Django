# Sử dụng Python 3.11 slim image làm base
FROM python:3.11-slim

# Set environment variables
# PYTHONUNBUFFERED: Không buffer output (giúp log hiển thị realtime)
# PYTHONDONTWRITEBYTECODE: Không tạo file .pyc
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Tạo và set working directory
WORKDIR /app

# Cài đặt system dependencies
RUN apt-get update && apt-get install -y \
    postgresql-client \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements và cài đặt Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy toàn bộ project vào container
COPY . .

# Tạo thư mục cho static files và media files
RUN mkdir -p /app/staticfiles /app/mediafiles

# Expose port 8000 (Django default port)
EXPOSE 8000

# Script để chạy migrations và start server
CMD ["sh", "-c", "python ecommerce_project/manage.py migrate && python ecommerce_project/manage.py runserver 0.0.0.0:8000"]
