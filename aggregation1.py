from pymongo import *
from datetime import *

url = 'mongodb+srv://mrugeria:93A4k4AeXjl05As8@csci112jigutelecom.kipbi.mongodb.net/'
conn = MongoClient(url)
db_in = conn['location']
coll_in = db_in['locationDetectionLog']

pipeline = [
    {
        '$match': {
            'subsProfile.sex': 'Female',
            'subsProfile.age': {
                '$gte': 22,
                '$lte': 50
            },
            'subsProfile.cityAddress': 'Busan',
            'timestamp': {
                '$gte': datetime(2024,9,1),
                '$lte': datetime(2024,9,30)
            },
            'latitude': 37.5503,
            'longitude': 126.9971
        }
    },
    {
        '$group': {
            '_id': '$msisdn'
        }
    },
    {
        '$project': {
            '_id': True
        }
    },
    {
        '$out': { 'db': 'marketing', 'coll': 'rugeria_yuppiesPromo' }
    }
]

res = coll_in.aggregate(pipeline)

print(res)