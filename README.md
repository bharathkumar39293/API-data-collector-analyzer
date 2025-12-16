# API Data Collector & Analyzer

A small Python utility that fetches data from a public REST API, persists it using SQLite, runs basic analysis, and exports results to JSON and CSV. The focus is on clean structure, data validation, and simple backend-style workflows.

## How to run
1. Ensure Python 3.x is installed.
2. Install dependencies:
pip install -r requirements.txt

markdown
Copy code
3. Run the script:
python main.py

css
Copy code
Optionally, pass a keyword for filtering:
python main.py "your keyword"

csharp
Copy code

## What it does
- Fetches posts from `https://jsonplaceholder.typicode.com/posts`
- Validates and normalizes API responses
- Stores data in a local SQLite database (`posts.db`)
- Runs basic analysis:
- Count of posts per user
- Longest post by body length
- Keyword-based filtering (default: `qui`)
- Exports analysis results to `output.json` and `output.csv`

## Example output
`output.json` (truncated):
```json
{
"total_posts": 100,
"posts_per_user": [{"user_id": 1, "post_count": 10}],
"longest_post": {"id": 13, "user_id": 2, "body_length": 225},
"keyword": "qui",
"keyword_match_count": 89
}
output.csv:

python-repl
Copy code
user_id,post_count
1,10
2,10
...
Design notes
Logic is separated into fetch, persistence, analysis, and export layers.

External data is validated before being stored or processed.

SQLite is used for simplicity and idempotent re-runs.

No web frameworks are used; the goal is to demonstrate core Python and backend fundamentals.

What I learned
Designing small, composable Python modules with clear responsibilities

Handling API failures and malformed data defensively

Using SQLite for lightweight persistence and repeatable data processing.