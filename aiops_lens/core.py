import re, os
from collections import Counter

LEVEL_RE = re.compile(r"\b(ERROR|WARN|WARNING|CRITICAL|INFO|DEBUG)\b")

def analyze(path):
    counts = Counter()
    lines = 0
    errors = []
    with open(path) as f:
        for line in f:
            lines += 1
            m = LEVEL_RE.search(line)
            if m:
                counts[m.group(1).upper()] += 1
            if m and m.group(1).upper() in ("ERROR", "CRITICAL"):
                errors.append(line.rstrip())
    spike = len(errors) >= 3
    return {"lines": lines, "counts": dict(counts), "error_count": len(errors),
            "spike": spike, "sample": errors[:3]}
