import csv
from pathlib import Path

csv_path = Path("data/sample/youtube_scored.csv")
sql_path = Path("sql/update_sentiments.sql")
sql_path.parent.mkdir(parents=True, exist_ok=True)

lines = []
with csv_path.open("r", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        cid = (r.get("comment_id") or "").replace("'", "''")
        score = float(r.get("sentiment_compound") or 0.0)
        label = (r.get("sentiment_label") or "neutral").replace("'", "''")
        lines.append(
            f"UPDATE youtube_comments "
            f"SET sentiment_compound = {score:.4f}, sentiment_label = '{label}' "
            f"WHERE comment_id = '{cid}';"
        )

sql_path.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {len(lines)} UPDATE statements to {sql_path}")