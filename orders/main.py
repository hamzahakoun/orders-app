from orders.types import Product
import os 
from orders.middlewares import auth
from aiokafka import AIOKafkaProducer
from fastapi import FastAPI,Request
from contextlib import asynccontextmanager
from dotenv import load_dotenv
import json


# load env variables 
load_dotenv()

# docker compose will provide these values
TOPIC=os.getenv("topic","")
BOOTSTRAP_SERVERS=os.getenv("bootstrap_servers","")

@asynccontextmanager
async def ls(_: FastAPI):
    await producer.start()
    yield 
    await producer.stop()

app = FastAPI(lifespan=ls)
app.middleware("http")(auth)

producer = AIOKafkaProducer(
    bootstrap_servers=BOOTSTRAP_SERVERS,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

@app.get("/healthz")
async def health():
    return "Ok !"

@app.post("/order")
async def order(order:Product,request: Request):
    await producer.send_and_wait(TOPIC,{**dict(order),'username':request.state.username})
    return "Done"