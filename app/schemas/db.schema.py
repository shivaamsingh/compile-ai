from pydantic import BaseModel
from typing import List

class Column(BaseModel):
    name: str
    type: str

class Table(BaseModel):
    table_name: str
    columns: List[Column]

class DBSchema(BaseModel):
    database: str
    tables: List[Table]
