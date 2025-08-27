
import json

class Pub:

    def __init__(self):
        self.interesting=r"C:\Users\gmth0\OneDrive\Desktop\data golan\cafca_project11\data\newsgroups_interesting (3).json"
        self.not_interesting="../data/newsgroups_not_interesting (3).json"
        self.interesting_categories=['alt.atheism',
                                     'comp.graphics',
                                     'comp.os.ms-windows.misc',
                                     'comp.sys.ibm.pc.hardware',
                                     'comp.sys.mac.hardware',
                                     'comp.windows.x',
                                     'misc.forsale',
                                     'rec.autos',
                                     'rec.motorcycles',
                                     'rec.sport.baseball']
        self.not_interesting_categories=['rec.sport.hockey',
                                         'sci.crypt',
                                         'sci.electronics',
                                         'sci.med',
                                         'sci.space',
                                         'soc.religion.christian',
                                         'talk.politics.guns',
                                         'talk.politics.mideast',
                                         'talk.politics.misc',
                                         'talk.religion.misc']


    def get_interesting(self):
        with open(self.interesting,"r",encoding="utf-8") as json_file:
            data = json.load(json_file)
        return data

    def get_categori_intresting(self):
        return self.interesting_categories

    def get_categori_not_interesting(self):
        return self.not_interesting_categories


    def get_not_interesting(self):
        with open(self.not_interesting,"r",encoding="utf-8") as json_file:
            data = json.load(json_file)
        return data

# a=Pub()
# print(a.get_interesting())
# print(a.get_not_interesting())