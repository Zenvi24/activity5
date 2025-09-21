from pymongo import *
from datetime import *

url = 'mongodb+srv://mrugeria:93A4k4AeXjl05As8@csci112jigutelecom.kipbi.mongodb.net/'
conn = MongoClient(url)
db_in = conn['promo']
coll_in = db_in['promoAvailments']

pipeline = [
    {
        '$match': {
            'promo': 'GODATA',
            'denom': 1000,
            'availmentDate': {
                '$gte': datetime(2024,6,1),
                '$lte': datetime(2024,9,30)
            }
        }
    },
    {
        '$group': {
            '_id': '$msisdn',
            'totalSpend': { '$sum': '$denom' }
        }
    },
    {
        '$match': {
            'totalSpend': {
                '$gte': 7000
            }
        }
    },
    {
        '$project': {
            '_id': True
        }
    },
    {
        '$out': { 'db': 'marketing', 'coll': 'rugeria_goDataPromo' }
    }
]

coll_in.aggregate(pipeline)