from idlelib.iomenu import errors

from bson import ObjectId
from pymongo import MongoClient
import os


class DAL:
    def __init__(self):
        self.client = MongoClient('localhost', 27017)
        self.host = os.getenv("DB_HOST", "localhost")
        self.db_name = os.getenv("DB_NAME", "messages")
        self.collection_name = os.getenv("COLLECTION_NAME", "not_interesting")
        self.db_port = os.getenv("DB_PORT", "27017")

    def coonect(self):
        try:
            self.client = MongoClient(f"mongodb://{self.host}:{self.db_port}")
            self.client.admin.command('ping')
            print(f"Connected to {self.host}:{self.db_port}")
        except errors.ServerSelectionTimeoutError as e:
            print(f"ServerSelectionTimeoutError: {e}")
            raise
        except errors.ConnectionFailure as e:
            print(f"ConnectionFailure: {e}")
            raise
        except errors.ConfigurationError as e:
            print(f"ConfigurationError: {e}")
            raise
        except Exception as e:
            print(f"Unexpected error: {e}")
            raise

    def insert_data(self, data):
        try:
            self.coonect()
            db = self.client[self.db_name]
            collection = db[self.collection_name]
            for k in data:
                new_data = k
                insert_id = collection.insert_one(new_data).inserted_id

        except Exception as e:
            print(f"Unexpected error: {e}")
            raise
        finally:
            self.close()

    def get_all_data(self):
        try:
            self.coonect()
            db = self.client[self.db_name]
            collection = db[self.collection_name]
            all_data = list(collection.find({},{"_id":0}))
            return all_data

        except Exception as e:
            print(f"Unexpected error: {e}")
            raise
        finally:
            self.close()

    def close(self):
        self.client.close()






