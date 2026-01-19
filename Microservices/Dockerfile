FROM python:3.10-slim

WORKDIR /app

# Cài đặt các thư viện cần thiết
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy toàn bộ mã nguồn vào container
COPY . .

# Mặc định (sẽ được ghi đè bởi docker-compose)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]