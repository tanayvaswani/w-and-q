import random
from datetime import datetime

from json import dumps
from time import sleep
from uuid import uuid4

import redis

import config


def redis_db():
    db = redis.Redis(
        host=config.REDIS_HOST,
        port=config.REDIS_PORT,
        db=config.REDIS_DB_NUMBER,
        password=config.REDIS_PASSWORD,
        decode_responses=True,
    )

    db.ping()

    return db



def push_back_message(db: redis.Redis, message: str):
    db.lpush(config.REDIS_QUEUE_NAME, message)

def pop_message(db: redis.Redis):
    _, message_json = db.brpop(config.REDIS_QUEUE_NAME)
    return message_json

