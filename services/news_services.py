
import httpx

BASE_URL = "https://hacker-news.firebaseio.com/v0"


def get_top_stories(limit=10):

    try:
        with httpx.Client(timeout=10) as client:

            # Step 1: Get the IDs of top stories
            response = client.get(f"{BASE_URL}/topstories.json")
            response.raise_for_status()

            story_ids = response.json()

            stories = []

            # Step 2: Fetch details for only the first 'limit' stories
            for story_id in story_ids[:limit]:

                story_response = client.get(
                    f"{BASE_URL}/item/{story_id}.json"
                )
                story_response.raise_for_status()

                story = story_response.json()

                if story and story.get("title"):

                    story_data = {
                        "id": story_id,
                        "title": story["title"],
                        "by": story.get("by", "Unknown"),
                        "score": story.get("score", 0),
                        "url": story.get(
                            "url",
                            f"https://news.ycombinator.com/item?id={story_id}"
                        ),
                        "time": story.get("time"),
                        "comments": story.get("descendants", 0)
                    }

                    stories.append(story_data)

            return stories

    except httpx.HTTPStatusError as e:
        raise ValueError(
            f"Hacker News API returned status {e.response.status_code}"
        )

    except httpx.RequestError:
        raise ConnectionError("Unable to connect to Hacker News")
