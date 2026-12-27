from fastapi import FastAPI, HTTPException, Query
from schemas import SearchResponse
from services.github_services import search_github_repositories
from schemas import NewsResponse
from services.news_services import get_top_stories
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError  
from database import engine

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to DevRadar"}


@app.get("/search", response_model=SearchResponse)
def search_repositories(
    technology: str = Query(
        ...,
        min_length=1,
        max_length=50
    ),
    language: str | None = Query(default=None)
):

    try:
        return search_github_repositories(technology, language)

    except ValueError as e:
        raise HTTPException(status_code=502, detail=str(e))

    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=str(e))

@app.get("/news/top",response_model=NewsResponse)
def top_news(
    limit:int = Query(default=10,ge=1,le=30) 
):
    try:
        stories=get_top_stories(limit)
        return {
            "total":len(stories),
            "stories":stories
        }
    except ValueError as e:
        raise HTTPException(status_code=502,detail=str(e))
    except ConnectionError as e:
        raise HTTPException(status_code=503,detail=str(e))

@app.get("/db-check")
def check_database():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {
            "status":"success",
            "message":"Devradar connected to postgres"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            details="Database connection failed"
        )