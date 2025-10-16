from datetime import *
from random import *
from pymongo import *

def insertToMongo (logs):
    # url = 'mongodb+srv://mrugeria:93A4k4AeXjl05As8@csci112jigutelecom.kipbi.mongodb.net/'
    conn = MongoClient('localhost', 27017)
    db = conn['promo']
    coll = db['promoAvailments']

    coll.insert_many(logs)

def generateSubscribers():
    i = 0
    subsList = []

    while i < 500:
        msisdnNum = randint(100000000,999999999)
        msisdn = '82' + str(msisdnNum)

        imsiNum = randint(1000000000000,9999999999999)
        imsi = '82' + str(imsiNum)

        doc = {
            'msisdn': msisdn,
            'imsi': imsi
        }

        subsList.append(doc)

        i+= 1

    return subsList

def generatePromoAvailments(subsList):
    i = 0
    promoAvailments = []
    promos = ['GODATA', 'GOTXT', 'GOCALL', 'GOUNLI', 'GOPLUS', 'GOEDUC', 'GOSTREAM']
    denoms = [1000, 3000, 5000, 7000, 10000]

    while i < 100000:
        subIndex = randint(0,499)
        promoIndex = randint(0,6)
        denomIndex = randint(0,4)

        promo = promos[promoIndex]
        denom = denoms[denomIndex]

        randDay = randint(1,28)
        randMonth = randint(1,9)
        availmentDate = datetime(2024, randMonth, randDay)

        if denom == 1000:
            expiryDate = availmentDate + timedelta(days=1)
        elif denom == 3000:
            expiryDate = availmentDate + timedelta(days=3)
        elif denom == 5000:
            expiryDate = availmentDate + timedelta(days=5)
        elif denom == 7000:
            expiryDate = availmentDate + timedelta(days=7)
        elif denom == 10000:
            expiryDate = availmentDate + timedelta(days=15)

        finalDoc = {
            'msisdn': subsList[subIndex]['msisdn'],
            'imsi': subsList[subIndex]['imsi'],
            'promo': promos[promoIndex],
            'denom': denoms[denomIndex],
            'availmentDate': availmentDate,
            'expiryDate': expiryDate
        }

        promoAvailments.append(finalDoc)

        i += 1

    return promoAvailments

subsList = generateSubscribers()
docs = generatePromoAvailments(subsList)
insertToMongo(docs)