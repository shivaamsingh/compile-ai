from pydantic import BaseModel
from typing import List


class Entity(BaseModel):
    name: str
    fields: List[str]


class IRSchema(BaseModel):
    app_name: str
    entities: List[Entity]
    roles: List[str]
    features: List[str]