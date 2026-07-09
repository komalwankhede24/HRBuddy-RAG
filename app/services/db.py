from pymongo import MongoClient
from ..config import settings


def init_db(DATABASE_URL:str):
    return MongoClient(settings.DATABASE_URL)
