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


class NewsStory(BaseModel):
    id: int
    title: str
    by: str
    score: int
    url: str
    time: int | None
    comments: int


class NewsResponse(BaseModel):
    total: int
    stories: List[NewsStory]
