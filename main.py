from fastapi import FastAPI, HTTPException, Query
from schemas import SearchResponse
from services.github_services import search_github_repositories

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