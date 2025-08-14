import os
import json
import csv
from datetime import datetime
from kafka import KafkaConsumer

KAFKA_TOPIC = 'tweets'
KAFKA_SERVERS = os.environ.get('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')
OUTPUT_DIR = '/output'

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

consumer = KafkaConsumer(
    KAFKA_TOPIC,
    bootstrap_servers=KAFKA_SERVERS,
    group_id='tweets-consumer',
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset='earliest',
    enable_auto_commit=True
)

current_minute = None
current_file = None
current_writer = None

def get_filename_by_dt(dt_str):
    dt_obj = datetime.strptime(dt_str, '%a %b %d %H:%M:%S +0000 %Y')
    return dt_obj.strftime('tweets_%d_%m_%Y_%H_%M.csv')

try:
    for msg in consumer:
        author_id = msg.value.get('author_id')
        created_at = msg.value.get('created_at')
        text = msg.value.get('text')
        fname = get_filename_by_dt(created_at)

        fpath = os.path.join(OUTPUT_DIR, fname)
        write_header = not os.path.exists(fpath)

        with open(fpath, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if write_header:
                writer.writerow(['author_id', 'created_at', 'text'])
            writer.writerow([author_id, created_at, text])
except KeyboardInterrupt:
    print("Stopped.")