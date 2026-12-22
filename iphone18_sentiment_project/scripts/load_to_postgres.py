import json
import os
from pathlib import Path
from dotenv import load_dotenv
import psycopg

load_dotenv()
db_url = os.getenv("DATABASE_URL")
if not db_url:
    raise RuntimeError("Missing DATABASE_URL in .env")

data_path = Path("data/sample/youtube_cleaned.jsonl")

insert_sql = """
INSERT INTO youtube_comments (
    comment_id, platform, video_id, video_title, channel,
    video_published_at, author, text, likes, comment_published_at
)
VALUES (
    %(comment_id)s, %(platform)s, %(video_id)s, %(video_title)s, %(channel)s,
    %(video_published_at)s, %(author)s, %(text)s, %(likes)s, %(comment_published_at)s
)
ON CONFLICT (comment_id) DO NOTHING;
"""

loaded = 0
with data_path.open("r", encoding="utf-8") as f, psycopg.connect(db_url) as conn:
    with conn.cursor() as cur:
        for line in f:
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            row["video_published_at"] = row.get("video_published_at") or None
            row["comment_published_at"] = row.get("comment_published_at") or None
            cur.execute(insert_sql, row)
            loaded += 1
    conn.commit()

print(f"Processed {loaded} rows into youtube_comments")