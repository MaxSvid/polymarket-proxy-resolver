FROM python:3.13-slim
WORKDIR /app
RUN pip install --no-cache-dir "fastapi[standard]" requests
COPY . .
CMD ["fastapi", "run", "main.py", "--port", "8000"]
