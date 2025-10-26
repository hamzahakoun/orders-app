from pydantic import BaseModel
from typing import Any 

class Payload(BaseModel) : 
    key : str
    value: Any


