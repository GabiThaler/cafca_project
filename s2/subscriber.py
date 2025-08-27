import json
from dal import dal
from kafka import KafkaProducer, KafkaConsumer

consumer = KafkaConsumer(
    's2',
    bootstrap_servers='localhost:9092',
    group_id='my-group',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)
dall =dal.DAL()

print("listening for messages")

for message in consumer:
    print("got a message ",message.value)
    dall.insert_data(message.value)
