FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY test_webhook.py test_webhook.py

CMD ["python", "test_webhook.py"]
