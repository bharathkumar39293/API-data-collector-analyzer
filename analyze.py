from collections import Counter


def count_posts_per_user(posts: list[dict]) -> list[dict]:
    counts = Counter(post["user_id"] for post in posts)
    return [{"user_id": user_id, "post_count": count} for user_id, count in counts.items()]


def find_longest_post(posts: list[dict]) -> dict | None:
    if not posts:
        return None
    longest = max(posts, key=lambda p: len(p.get("body", "")))
    return {
        "id": longest["id"],
        "user_id": longest["user_id"],
        "title": longest["title"],
        "body_length": len(longest.get("body", "")),
    }


def filter_posts_by_keyword(posts: list[dict], keyword: str) -> list[dict]:
    if not keyword:
        return posts
    keyword_lower = keyword.lower()
    return [
        post
        for post in posts
        if keyword_lower in post.get("title", "").lower()
        or keyword_lower in post.get("body", "").lower()
    ]

