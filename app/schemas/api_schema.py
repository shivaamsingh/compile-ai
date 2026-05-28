from pydantic import BaseModel
from typing import List

class Endpoint(BaseModel):
    path: str
    method: str
    description: str

class APISchema(BaseModel):
    framework: str
    endpoints: List[Endpoint]
