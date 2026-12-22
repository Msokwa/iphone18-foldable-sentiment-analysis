import csv
import math
from collections import Counter, defaultdict
from pathlib import Path

data_path = Path("data/sample/youtube_scored.csv")
out_dir = Path("outputs")
out_dir.mkdir(parents=True, exist_ok=True)

rows = []
with data_path.open("r", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        try:
            score = float(r.get("sentiment_compound") or 0.0)
        except ValueError:
            score = 0.0
        try:
            likes = int(float(r.get("likes") or 0))
        except ValueError:
            likes = 0
        rows.append({
            "label": (r.get("sentiment_label") or "neutral").strip().lower(),
            "score": score,
            "likes": likes,
            "video_id": r.get("video_id") or "",
            "title": (r.get("video_title") or r.get("video_id") or "Unknown")[:34],
        })

order = ["positive", "neutral", "negative"]
label_counts = Counter(r["label"] for r in rows)
mean_score = sum(r["score"] for r in rows) / max(len(rows), 1)

# 1. Summary report
summary_lines = [
    f"Total comments: {len(rows)}",
    f"Mean VADER compound: {mean_score:.4f}",
    "Counts by sentiment:",
    *[f"  {k}: {label_counts[k]}" for k in order],
]
(out_dir / "sentiment_summary.txt").write_text("\n".join(summary_lines), encoding="utf-8")
print("\n".join(summary_lines))

def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )

# 2. Sentiment counts SVG
colors = {"positive": "#2a9d8f", "neutral": "#6c757d", "negative": "#e76f51"}
max_c = max([label_counts[k] for k in order] + [1])
bars = []
for i, k in enumerate(order):
    v = label_counts[k]
    h = int((v / max_c) * 210)
    x = 90 + i * 170
    y = 260 - h
    bars.append(
        f'<rect x="{x}" y="{y}" width="110" height="{h}" fill="{colors[k]}" rx="4"/>'
        f'<text x="{x+55}" y="{y-8}" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="bold">{v}</text>'
        f'<text x="{x+55}" y="285" text-anchor="middle" font-family="sans-serif" font-size="14">{k}</text>'
    )
svg_counts = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="620" height="330">'
    '<text x="310" y="32" text-anchor="middle" font-family="sans-serif" font-size="18" font-weight="bold">iPhone 18 Foldable Comments by VADER Sentiment</text>'
    '<line x1="60" y1="260" x2="590" y2="260" stroke="#333" stroke-width="2"/>'
    + "".join(bars) + "</svg>"
)
(out_dir / "sentiment_counts.svg").write_text(svg_counts, encoding="utf-8")

# 3. Compound score histogram SVG (20 bins from -1 to 1)
bins = [0] * 20
for r in rows:
    idx = min(19, max(0, int((r["score"] + 1.0) / 2.0 * 20)))
    bins[idx] += 1
max_b = max(bins + [1])
rects = []
for i, v in enumerate(bins):
    h = int((v / max_b) * 200)
    x = 60 + i * 26
    y = 250 - h
    rects.append(f'<rect x="{x}" y="{y}" width="22" height="{h}" fill="#457b9d"/>')
svg_hist = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="620" height="310">'
    '<text x="310" y="30" text-anchor="middle" font-family="sans-serif" font-size="18" font-weight="bold">VADER Compound Score Distribution (-1 to +1)</text>'
    '<line x1="60" y1="250" x2="580" y2="250" stroke="#333" stroke-width="2"/>'
    + "".join(rects)
    + '<text x="60" y="275" font-family="sans-serif" font-size="12">-1.0</text>'
    + '<text x="310" y="275" text-anchor="middle" font-family="sans-serif" font-size="12">0.0</text>'
    + '<text x="580" y="275" text-anchor="end" font-family="sans-serif" font-size="12">+1.0</text></svg>'
)
(out_dir / "sentiment_distribution.svg").write_text(svg_hist, encoding="utf-8")

# 4. Top 8 videos stacked bar SVG
vid_totals = Counter(r["video_id"] for r in rows)
top_ids = [vid for vid, _ in vid_totals.most_common(8)]
by_vid = defaultdict(Counter)
vid_titles = {}
for r in rows:
    if r["video_id"] in top_ids:
        by_vid[r["video_id"]][r["label"]] += 1
        vid_titles[r["video_id"]] = r["title"]

max_v = max([sum(by_vid[vid].values()) for vid in top_ids] + [1])
rows_svg = []
for idx, vid in enumerate(top_ids):
    y = 60 + idx * 42
    x_cur = 250
    rows_svg.append(
        f'<text x="240" y="{y+18}" text-anchor="end" font-family="sans-serif" font-size="12">{esc(vid_titles[vid])}</text>'
    )
    for k in order:
        cnt = by_vid[vid][k]
        w = (cnt / max_v) * 320
        if w > 0:
            rows_svg.append(f'<rect x="{x_cur:.1f}" y="{y}" width="{w:.1f}" height="24" fill="{colors[k]}"/>')
            x_cur += w
    rows_svg.append(
        f'<text x="{x_cur+6:.1f}" y="{y+17}" font-family="sans-serif" font-size="12">{sum(by_vid[vid].values())}</text>'
    )
svg_vid = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="660" height="420">'
    '<text x="330" y="32" text-anchor="middle" font-family="sans-serif" font-size="18" font-weight="bold">Top Videos by Comment Volume &amp; Sentiment</text>'
    + "".join(rows_svg) + "</svg>"
)
(out_dir / "top_videos_sentiment.svg").write_text(svg_vid, encoding="utf-8")
print("Saved SVG charts and summary to outputs/")