import httpx


def search_github_repositories(technology, language=None):

    url = "https://api.github.com/search/repositories"

    search_query = technology

    if language:
        search_query = search_query + " language:" + language

    params = {
        "q": search_query,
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
        raise ValueError(
            f"GitHub API returned status {e.response.status_code}"
        )

    except httpx.RequestError:
        raise ConnectionError("Unable to connect to GitHub")