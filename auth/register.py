import jwt
from dotenv import load_dotenv
from fastapi import FastAPI
import os 
from auth.types import User
from core.http import Http
load_dotenv() 

# docker compose will provide these values
SECRET = os.getenv("secret","")
DB_CONNECTION_STRING=os.getenv("db_connection_string","")
app = FastAPI()

@app.get("/healthz")
async def health():
    return "Ok !"

@app.post("/register")
async def register(payload:User):
    encoded_jwt = jwt.encode(dict(payload), SECRET, algorithm="HS256")
    await Http.post(f"{DB_CONNECTION_STRING}/append/",{"key": "users","value": payload.username})
    return encoded_jwt
