import httpx
url="https://api.github.com/search/repositories"
a=input("Enter technology to search:")
params = {
    "q":a,
    "sort":"stars",
    "order":"desc",
    "per_page":10
}
try:
    response=httpx.get(url,params=params)
    print("Status code:",response.status_code)
    response.raise_for_status()
    data=response.json()
    print("TOtal repo found:",data["total_count"])
    for repo in data["items"]:
        description = repo["description"] or "No description available"
        language = repo["language"] or "Not specified"
        print("-------------------------")
        print("Repository:", repo["full_name"])
        print("Description:", description)
        
        print("Forks:", repo["forks_count"])
        print(repo["full_name"] ,language ," | ",repo["stargazers_count"],"Stars:")
        print("URL:", repo["html_url"])
except httpx.HTTPError as e:
    print("Something went wrong",e)