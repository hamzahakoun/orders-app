import asyncio
import json
import os
from aiokafka import AIOKafkaConsumer
from dotenv import load_dotenv
from logger import logger
from core.http import Http

load_dotenv()

# docker compose will provide these values
TOPIC=os.getenv("topic","")
GROUP_ID=os.getenv("group_id","")
BOOTSTRAP_SERVERS = os.getenv("bootstrap_servers","")
DB_CONNECTION_STRING=os.getenv("db_connection_string","")

async def consume() : 
    consumer = AIOKafkaConsumer(
        TOPIC,
        bootstrap_servers=BOOTSTRAP_SERVERS,
        group_id=GROUP_ID,
        auto_offset_reset='latest',
        enable_auto_commit=False,
        value_deserializer=lambda v: json.loads(v),
    )

    await consumer.start()
    async for msg in consumer : 
        logger.info(msg.value)
        resp = await Http.post(f"{DB_CONNECTION_STRING}/append/",{"key": "orders","value": msg.value})
        if resp.status_code == 200 : 
            consumer.commit() 

if __name__ == "__main__" : 
    asyncio.run(consume())