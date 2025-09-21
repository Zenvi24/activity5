import json
import subprocess
import os
import json
from pymongo import MongoClient
from bson import ObjectId
from datetime import datetime, date, time

class JSONEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, ObjectId):
            return str(obj)
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

def exportData():
    export_dir = "mongo_dump_json"
    os.makedirs(export_dir, exist_ok=True)

    mongo_host = "localhost"
    mongo_port = 27017
    client = MongoClient(host=mongo_host, port=mongo_port)

    dbs_and_collections = {
        "location": ["locationDetectionLog"],
        "promo": ["promoAvailments"],
        "marketing": ["rugeria_goDataPromo", "rugeria_yuppiesPromo"]
    }

    for db_name, collections in dbs_and_collections.items():
        for coll_name in collections:
            collection = client[db_name][coll_name]
            docs = list(collection.find())

            file_name = f"{db_name}_{coll_name}.json"
            file_path = os.path.join(export_dir, file_name)

            with open(file_path, "w") as f:
                json.dump(docs, f, cls=JSONEncoder)

            print(f"Exported {len(docs)} documents to {file_path}")

exportData()