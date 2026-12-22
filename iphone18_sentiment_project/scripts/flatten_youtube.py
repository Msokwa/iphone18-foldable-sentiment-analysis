import json
import re
from pathlib import Path

input_path = Path("data/raw/youtube_raw.json")
output_path = Path("data/sample/youtube_flat.jsonl")
output_path.parent.mkdir(parents=True, exist_ok=True)

with input_path.open("r", encoding="utf-8") as f:
    videos = json.load(f)

rows_written = 0

with output_path.open("w", encoding="utf-8") as out:
    for video in videos:
        video_id = video.get("video_id", "")
        video_title = video.get("title", "")
        channel = video.get("channel", "")
        video_published_at = video.get("published_at", "")
        comments = video.get("comments", [])

        for comment in comments:
            raw_text = comment.get("text", "")
            clean_text = re.sub(r"\s+", " ", raw_text).strip()
            if not clean_text:
                continue

            record = {
                "platform": video.get("platform", "youtube"),
                "video_id": video_id,
                "video_title": video_title,
                "channel": channel,
                "video_published_at": video_published_at,
                "comment_id": comment.get("comment_id", ""),
                "author": comment.get("author", ""),
                "text": clean_text,
                "likes": comment.get("likes", 0),
                "comment_published_at": comment.get("published_at", ""),
            }
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
            rows_written += 1

print(f"Wrote {rows_written} flattened comment rows to {output_path}")
