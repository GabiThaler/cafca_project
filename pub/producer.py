from kafka import KafkaProducer
from pub import Pub


producer = KafkaProducer(bootstrap_servers='localhost:9092')

pub = Pub()
message_s1=pub.get_interesting()
message_s2=message_s1.get_interesting()


for i in message_s1.data:
    message=f"hi cafca s1!!! message {i}"
    producer.send(topic='s1', value=message)
    print("sendded",message)



for i in message_s2.data:
    message=f"hi cafca s2!!! message {i}"
    producer.send(topic='s2', value=message)
    print("sendded",message)