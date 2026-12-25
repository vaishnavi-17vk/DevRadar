from pydantic import BaseModel
from typing import List

class Repository(BaseModel):
    name:str
    description:str
    stars:int
    forks:int
    language:str
    url:str

class SearchResponse(BaseModel):
    technology:str
    total_repositories:int
    results:List[Repository]