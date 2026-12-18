FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ ./app/
ENV APP_VERSION=development
EXPOSE 3000
CMD ["python", "app/app.py"]