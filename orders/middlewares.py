from fastapi import Request
from orders.utils import extract_token_from_header
from orders.exceptions import NotAuthenticatedError 
from jwt import ExpiredSignatureError,InvalidTokenError,decode
import os 

# docker compose will provide this value
SECRET = os.getenv("secret","")

#middleware to authenticate users (protected routes)
async def auth(request: Request, call_next) :
    try : 
        token = extract_token_from_header(request)
        if not token : 
            raise NotAuthenticatedError()
        
        #extract the authenticate username and attach it to the request object so it can be accessible from different endpoints
        payload:dict[str,str] = decode(token,SECRET,algorithms=["HS256"])
        request.state.username = payload.get("username")
        response = await call_next(request)
        return response
    
    except ExpiredSignatureError:
         raise NotAuthenticatedError()
    except InvalidTokenError:
         raise NotAuthenticatedError()