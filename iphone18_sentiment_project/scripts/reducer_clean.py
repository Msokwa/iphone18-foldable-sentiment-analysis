#!/usr/bin/env python3
import sys

seen_ids = set()

for line in sys.stdin:
    line = line.strip()
    if not line or "\t" not in line:
        continue

    comment_id, payload = line.split("\t", 1)
    if comment_id in seen_ids:
        continue

    seen_ids.add(comment_id)
    print(payload)