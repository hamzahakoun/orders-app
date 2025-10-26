from dotenv import load_dotenv
from fastapi import FastAPI
import os 
from db.types import Payload
import redis 
from typing import Any
import json
load_dotenv() 

# docker compose will provide these values
REDIS_PORT = int(os.getenv("redis_port",-1))
REDIS_HOST = os.getenv("redis_host","")

r = redis.Redis(REDIS_HOST,port=REDIS_PORT, decode_responses=True)
app = FastAPI()


@app.get("/healthz")
async def health() -> str :
    return "Ok !"

@app.post("/set")
async def set(payload:Payload) -> str :
    r.set(str(payload.key),json.dumps(payload.value))
    return "Done !"

@app.post("/append/") 
async def append(payload:Payload) -> str :
    r.rpush(str(payload.key),json.dumps(payload.value))
    return "Done !"
  
  
@app.get("/get/{key}") 
async def get(key:str) -> Any :
    return r.get(key)
  
@app.get("/lget/{key}") 
async def lget(key:str) -> Any :
    return r.lrange(key,0,-1)
