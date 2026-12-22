import json
import os
from pathlib import Path
from dotenv import load_dotenv
from googleapiclient.discovery import build

# Load YOUTUBE_API_KEY from the .env file in the project root
load_dotenv()
api_key = os.getenv("YOUTUBE_API_KEY")

if not api_key:
    raise RuntimeError("Missing YOUTUBE_API_KEY in .env")

youtube = build("youtube", "v3", developerKey=api_key)

search_response = youtube.search().list(
    q="foldable iPhone OR iPhone 18 foldable",
    part="id,snippet",
    type="video",
    publishedAfter="2026-09-01T00:00:00Z",
    publishedBefore="2026-11-30T23:59:59Z",
    maxResults=10,
).execute()

collected_data = []

for item in search_response.get("items", []):
    video_id = item["id"]["videoId"]
    snippet = item["snippet"]

    comments = []
    try:
        comment_response = youtube.commentThreads().list(
            part="snippet",
            videoId=video_id,
            maxResults=20,
            textFormat="plainText",
        ).execute()

        for thread in comment_response.get("items", []):
            top = thread["snippet"]["topLevelComment"]["snippet"]
            comments.append({
                "comment_id": thread["id"],
                "author": top["authorDisplayName"],
                "text": top["textDisplay"],
                "likes": top["likeCount"],
                "published_at": top["publishedAt"],
            })
    except Exception as exc:
        print(f"Skipping comments for {video_id}: {exc}")

    collected_data.append({
        "platform": "youtube",
        "video_id": video_id,
        "title": snippet["title"],
        "channel": snippet["channelTitle"],
        "published_at": snippet["publishedAt"],
        "comments": comments,
    })

output_path = Path("data/raw/youtube_raw.json")
output_path.parent.mkdir(parents=True, exist_ok=True)

with output_path.open("w", encoding="utf-8") as file:
    json.dump(collected_data, file, indent=2, ensure_ascii=False)

print(f"Saved {len(collected_data)} videos to {output_path}")