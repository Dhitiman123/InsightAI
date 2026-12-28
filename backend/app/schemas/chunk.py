from pydantic import BaseModel

class Chunk(BaseModel):
    chunk_index:int
    text:str