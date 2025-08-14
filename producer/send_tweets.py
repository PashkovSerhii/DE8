import csv
import os
import time
from kafka import KafkaProducer
from datetime import datetime
import json

KAFKA_TOPIC = "tweets"
KAFKA_SERVERS = os.environ.get('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')
DATA_PATH = '/data/sample.csv'

def get_now_utc_str():
    # Формат для 'created_at' поля як в Twitter
    return datetime.utcnow().strftime('%a %b %d %H:%M:%S +0000 %Y')

producer = KafkaProducer(
    bootstrap_servers=KAFKA_SERVERS,
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

with open(DATA_PATH, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        row['created_at'] = get_now_utc_str()
        producer.send(KAFKA_TOPIC, row)
        time.sleep(0.08)  # ~12-13 повідомлень/сек
producer.flush()
print("Done sending tweets to Kafka!")