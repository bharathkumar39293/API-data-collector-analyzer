import csv
import json
import sys
from pathlib import Path

from analyze import count_posts_per_user, filter_posts_by_keyword, find_longest_post
from database import create_connection, fetch_all_posts, init_db, insert_posts
from fetch_data import fetch_posts

DB_PATH = Path("posts.db")
OUTPUT_JSON = Path("output.json")
OUTPUT_CSV = Path("output.csv")


def export_json(data: dict, path: Path = OUTPUT_JSON) -> None:
    with path.open("w", encoding="utf-8") as fp:
        json.dump(data, fp, indent=2)


def export_posts_per_user_csv(posts_per_user: list[dict], path: Path = OUTPUT_CSV) -> None:
    with path.open("w", newline="", encoding="utf-8") as fp:
        writer = csv.DictWriter(fp, fieldnames=["user_id", "post_count"])
        writer.writeheader()
        writer.writerows(posts_per_user)


def main(keyword: str = "qui") -> None:
    posts = fetch_posts()

    conn = create_connection(DB_PATH)
    init_db(conn)
    insert_posts(conn, posts)

    stored_posts = fetch_all_posts(conn)

    posts_per_user = count_posts_per_user(stored_posts)
    longest_post = find_longest_post(stored_posts)
    keyword_hits = filter_posts_by_keyword(stored_posts, keyword)

    analysis = {
        "total_posts": len(stored_posts),
        "posts_per_user": posts_per_user,
        "longest_post": longest_post,
        "keyword": keyword,
        "keyword_match_count": len(keyword_hits),
    }

    export_json(analysis)
    export_posts_per_user_csv(posts_per_user)

    print(f"Fetched {len(posts)} posts.")
    print(f"Stored in {DB_PATH.resolve()}")
    print(f"Analysis written to {OUTPUT_JSON.resolve()} and {OUTPUT_CSV.resolve()}")


if __name__ == "__main__":
    keyword_arg = sys.argv[1] if len(sys.argv) > 1 else "qui"
    main(keyword_arg)

