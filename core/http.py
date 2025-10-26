import httpx
from typing import Any

class Http : 

    @classmethod 
    async def get(cls,url:str) -> httpx.Response: 
        async with httpx.AsyncClient() as client:
            r = await client.get(url)
            return r
        
    @classmethod 
    async def post(cls,url:str,payload:dict[str,Any]) -> httpx.Response: 
        async with httpx.AsyncClient() as client:
            r = await client.post(url,json=payload)
            return r
