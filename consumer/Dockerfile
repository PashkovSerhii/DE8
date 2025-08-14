FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY consume_tweets.py .
CMD ["python", "consume_tweets.py"]