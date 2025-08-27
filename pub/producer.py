from kafka import KafkaProducer
from pub import Pub
import json


producer = KafkaProducer(bootstrap_servers='localhost:9092',
                         delivery_timeout_ms=100000000)

pub = Pub()
data_interestring=pub.get_interesting()
data_not_interestring=pub.get_not_interesting()
categori_interesting=pub.get_categori_intresting()
categori_not_interesting=pub.get_categori_not_interesting()
len_intresting=len(data_interestring)
len_not_interesting=len(data_not_interestring)
message_interesting=[]
message_not_interesting=[]



for i in  range(len_intresting):
    if data_interestring[i]["category"] in categori_interesting:
        massage=data_interestring.pop(i)
        message_interesting.append(massage)
        categori_interesting.remove(massage["category"])
    if not categori_interesting:
        break


for i in  range(len_not_interesting):
    if data_not_interestring[i]["category"] in categori_not_interesting:
        massage=data_not_interestring.pop(i)
        message_not_interesting.append(massage)
        categori_not_interesting.remove(massage["category"])
    if not categori_not_interesting:
        break


producer.send(topic='s1', value=json.dumps(message_interesting).encode('utf-8'))
producer.send(topic='s2', value=json.dumps(message_not_interesting).encode('utf-8'))
producer.close()