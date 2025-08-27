import json
from kafka import KafkaProducer, KafkaConsumer
from dal import dal

class Subscriber():
    def __init__(self):
        self.consumer = KafkaConsumer(
        's1',
        bootstrap_servers='localhost:9092',
        group_id='my-group',
        value_deserializer=lambda x: json.loads(x.decode('utf-8'))
        )

        self.dall = dal.DAL()



    def Lisener(self):
        print("listening for messages")
        for message in self.consumer:
            print("got a message ", message.value)
            self.dall.insert_data(message.value)








# for message in consumer:
#     dall.insert_data(message.value)
#     print("data inserted")