#!/usr/bin/env python3
import json
import re
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    try:
        record = json.loads(line)
    except json.JSONDecodeError:
        continue

    comment_id = str(record.get("comment_id", "")).strip()
    text = re.sub(r"\s+", " ", str(record.get("text", ""))).strip()

    if not comment_id or not text:
        continue

    record["text"] = text
    print(f"{comment_id}\t{json.dumps(record, ensure_ascii=False)}")