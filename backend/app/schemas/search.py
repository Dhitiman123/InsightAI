from pydantic import BaseModel

class SearchRequest(BaseModel):
    query: str

class SearchResult(BaseModel):
    score:float
    document_id:int
    filename:str
    chunk_index:int
    text:str

class SearchResponse(BaseModel):
    matches:list[SearchResult]
    
