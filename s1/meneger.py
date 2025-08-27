from dal import dal
from subscriber import Subscriber


class Meneger():
    def __init__(self):
        self.dall = dal.DAL()
        self.subscriber = Subscriber()


    def get_all_data(self):
        data=self.dall.get_all_data()
        return data

    def lesiner(self):
        ss=self.subscriber.Lisener()



mm=Meneger()
mm.get_all_data()