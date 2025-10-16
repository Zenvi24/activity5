from faker import *
from unidecode import *
from datetime import *
from random import *
from pymongo import *

def insertToMongo (logs):
    # url = 'mongodb+srv://mrugeria:93A4k4AeXjl05As8@csci112jigutelecom.kipbi.mongodb.net/'
    conn = MongoClient('localhost', 27017)
    db = conn['location']
    coll = db['locationDetectionLog']

    coll.insert_many(logs)

def createSubs():
    i = 0
    fake = Faker('ko_KR')
    addresses = ['Seoul', 'Busan', 'Suwon', 'Daejon', 'Incheon', 'Daegu', 'Ulsan', 'Jeonju', 'Changwon', 'Gwangju']
    sexes = ['Male','Female']

    subsList = []

    while i < 500:

        msisdnNum = randint(100000000,999999999)
        msisdn = '82' + str(msisdnNum)

        koreanName = fake.name()
        koreanFirstName = unidecode(koreanName[0])
        koreanLastName = unidecode(koreanName[1])

        age = randint(16,60)

        addressIndex = randint(0,9)
        cityAddress = addresses[addressIndex]

        imsiNum = randint(1000000000000,9999999999999)
        imsi = '82' + str(imsiNum)

        sexIndex = randint(0,1)
        sex = sexes[sexIndex]

        finalSub = {
            'msisdn': msisdn,
            'subsProfile': {
                'firstName': koreanFirstName,
                'lastName': koreanLastName,
                'age': age,
                'sex': sex,
                'cityAddress': cityAddress
            },
            'imsi': imsi
        }

        subsList.append(finalSub)

        i += 1

    return subsList

def generateLocations(subs):
    i = 0
    locationLog = []

    cities = ['Seoul', 'Busan', 'Suwon', 'Daejon', 'Incheon', 'Daegu', 'Ulsan', 'Jeonju', 'Changwon', 'Gwangju']

    coordinates = {
        'Seoul': { 'lat': 37.5503, 'long': 126.9971 },
        'Busan': { 'lat': 35.1731, 'long': 129.0714 },
        'Incheon': { 'lat': 37.4752, 'long': 126.6313 },
        'Daegu': { 'lat': 35.8501, 'long': 128.5206 },
        'Daejon': { 'lat': 36.3578, 'long': 127.3868 },
        'Gwangju': { 'lat': 35.1501, 'long': 126.8559 },
        'Suwon': { 'lat': 37.2668, 'long': 127.0015 },
        'Ulsan': { 'lat': 35.5377, 'long': 129.3280 },
        'Jeonju': { 'lat': 35.8397, 'long': 127.1293 },
        'Changwon': { 'lat': 35.2470, 'long': 128.6542 }
    }

    while i < 200000:
        subsIndex = randint(0,499)
        citiesIndex = randint(0,9)

        coor = coordinates[cities[citiesIndex]]

        randDay = randint(1,28)
        randMonth = randint(1,9)
        timestamp = datetime(2024, randMonth, randDay)

        finalDoc = {
            'msisdn': subs[subsIndex]['msisdn'],
            'subsProfile': {
                'firstName': subs[subsIndex]['subsProfile']['firstName'],
                'lastName': subs[subsIndex]['subsProfile']['lastName'],
                'age': subs[subsIndex]['subsProfile']['age'],
                'sex': subs[subsIndex]['subsProfile']['sex'],
                'cityAddress': subs[subsIndex]['subsProfile']['cityAddress']
            },
            'imsi': subs[subsIndex]['imsi'],
            'latitude': coor['lat'],
            'longitude': coor['long'],
            'timestamp': timestamp
        }

        locationLog.append(finalDoc)

        i += 1

    return locationLog

subs = createSubs()
locationLog = generateLocations(subs)
insertToMongo(locationLog)