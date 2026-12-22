import csv
from pathlib import Path
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

input_path = Path("data/sample/youtube_cleaned.csv")
output_path = Path("data/sample/youtube_scored.csv")

analyzer = SentimentIntensityAnalyzer()

with input_path.open("r", encoding="utf-8", newline="") as src, output_path.open(
    "w", encoding="utf-8", newline=""
) as dst:
    reader = csv.DictReader(src)
    fieldnames = list(reader.fieldnames or []) + ["sentiment_compound", "sentiment_label"]
    writer = csv.DictWriter(dst, fieldnames=fieldnames)
    writer.writeheader()

    count = 0
    for row in reader:
        text = row.get("text") or ""
        score = analyzer.polarity_scores(text)["compound"]
        if score >= 0.05:
            label = "positive"
        elif score <= -0.05:
            label = "negative"
        else:
            label = "neutral"

        row["sentiment_compound"] = f"{score:.4f}"
        row["sentiment_label"] = label
        writer.writerow(row)
        count += 1

print(f"Scored {count} rows -> {output_path}")