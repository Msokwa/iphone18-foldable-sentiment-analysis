import csv
import json
from pathlib import Path

input_path = Path("data/sample/youtube_cleaned.jsonl")
output_path = Path("data/sample/youtube_cleaned.csv")

columns = [
    "comment_id",
    "platform",
    "video_id",
    "video_title",
    "channel",
    "video_published_at",
    "author",
    "text",
    "likes",
    "comment_published_at",
]

rows_written = 0
with input_path.open("r", encoding="utf-8") as src, output_path.open(
    "w", encoding="utf-8", newline=""
) as dst:
    writer = csv.DictWriter(dst, fieldnames=columns, extrasaction="ignore")
    writer.writeheader()
    for line in src:
        line = line.strip()
        if not line:
            continue
        row = json.loads(line)
        row.setdefault("platform", "youtube")
        row["video_published_at"] = row.get("video_published_at") or ""
        row["comment_published_at"] = row.get("comment_published_at") or ""
        row["likes"] = row.get("likes", 0)
        writer.writerow(row)
        rows_written += 1

print(f"Wrote {rows_written} rows to {output_path}")