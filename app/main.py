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


def push_message(db: redis.Redis, message: str):
    db.lpush(config.REDIS_QUEUE_NAME, message)


def main(num_messages: int, delay: float = 1):
    db = redis_db()

    for i in range(num_messages):
        message = {
            "id": str(uuid4()),
            "timestamp": datetime.now().isoformat(),
            "data": {
                "message": f"Message {i}",
                "x": random.randrange(0, 100),
                "y": random.randrange(0, 100),
            },
        }

        message_json = dumps(message)

        print(f"Pushing message {i + 1}, (id={message['id']})")
        push_message(db, message_json)

        sleep(delay)


if __name__ == "__main__":
    main(30, 0.1)