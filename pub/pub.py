
import json

class Pub:

    def __init__(self):
        self.interesting=r"C:\Users\gmth0\OneDrive\Desktop\data golan\cafca_project11\data\newsgroups_interesting.json"
        self.not_interesting="../data/newsgroups_not_interesting.json"

    def get_interesting(self):
        with open(self.interesting,"r",encoding="utf-8") as json_file:
            data = json.load(json_file)
        return data

    def get_not_interesting(self):
        with open(self.not_interesting,"r",encoding="utf-8") as json_file:
            data = json.load(json_file)
        return data

# a=Pub()
# print(a.get_interesting())
# print(a.get_not_interesting())