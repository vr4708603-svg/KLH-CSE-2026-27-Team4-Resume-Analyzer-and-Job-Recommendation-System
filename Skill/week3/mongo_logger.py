
from pymongo import MongoClient
from datetime import datetime

MONGO_URI = "mongodb://localhost:27017"

client = MongoClient(MONGO_URI)

db = client["llm_monitoring"]
collection = db["call_logs"]


def log_call(data):
    data["timestamp"] = datetime.now()
    collection.insert_one(data)


def get_logs():
    return list(collection.find({}, {"_id": 0}))
