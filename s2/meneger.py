from dal import dal



class Meneger():
    def __init__(self):
        self.dall = dal.DAL()


    def get_all_data(self):
        data=self.dall.get_all_data()
        return data


mm=Meneger()
mm.get_all_data()