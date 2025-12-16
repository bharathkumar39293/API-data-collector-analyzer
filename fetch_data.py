import requests

DEFAULT_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_posts(url: str = DEFAULT_URL, timeout: int = 10) -> list[dict]:
    """
    Fetch posts from a public API and return a list of dicts.
    Raises RuntimeError on any failure so callers can handle or crash fast.
    """
    try:
        response = requests.get(url, timeout=timeout)
    except requests.RequestException as exc:
        raise RuntimeError(f"Request failed: {exc}") from exc

    if response.status_code != 200:
        raise RuntimeError(f"Unexpected status code: {response.status_code}")

    try:
        data = response.json()
    except ValueError as exc:
        raise RuntimeError("Response was not valid JSON") from exc

    if not isinstance(data, list):
        raise RuntimeError("Expected a list of posts")

    posts = []
    for item in data:
        if not isinstance(item, dict):
            continue
        try:
            post_id = int(item["id"])
            user_id = int(item["userId"])
            title = str(item.get("title", "")).strip()
            body = str(item.get("body", "")).strip()
        except (KeyError, ValueError, TypeError):
            continue
        posts.append({"id": post_id, "user_id": user_id, "title": title, "body": body})

    if not posts:
        raise RuntimeError("No valid posts found in response")

    return posts

