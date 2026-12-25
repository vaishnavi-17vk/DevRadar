
import httpx
from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to DevRadar"}

@app.get("/search")
def search_repositories(technology: str):
    url = "https://api.github.com/search/repositories"

    params = {
        "q": technology,
        "sort": "stars",
        "order": "desc",
        "per_page": 10
    }

    try:
        response = httpx.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        repositories = []

        for repo in data["items"]:
            repository = {
                "name": repo["full_name"],
                "description": repo["description"] or "No description available",
                "stars": repo["stargazers_count"],
                "forks": repo["forks_count"],
                "language": repo["language"] or "Not specified",
                "url": repo["html_url"]
            }

            repositories.append(repository)

        return {
            "technology": technology,
            "total_repositories": data["total_count"],
            "results": repositories
        }

    except httpx.HTTPStatusError as e:
        raise HTTPException(
            status_code=502,
            detail=f"GitHub API returned status {e.response.status_code}"
        )

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Unable to connect to GitHub"
        )
