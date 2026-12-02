"""Text analyzer"""
from __future__ import annotations

import argparse
import re
from collections import Counter
from collections.abc import Sized
from pathlib import Path

STOP_WORDS = {
    "the", "a", "an", "and", "or", "but", "if", "to", "of", "in", "on",
    "и", "в", "не", "на", "с", "что", "как", "это", "по", "за",
    "а", "но", "же", "так", "то", "у", "из", "о", "для", "к",
}

WORD_RE = re.compile(r"[\w'-]+", re.UNICODE)
SENT_RE = re.compile(r"[.!?]+\s*", re.UNICODE)


def analyze(text: str, stop: set[str]) -> dict[str, int | float | list[str] | list[tuple[str, int]] | list[Sized]]:
    words = [w.lower() for w in WORD_RE.findall(text)]
    sentences = [s for s in SENT_RE.findall(text) if s.strip()]
    counts = Counter(w for w in words if w not in stop)
    return {
        "total_words": len(words),
        "unique_words": len(set(words)),
        "avg_word_len": round(sum(len(w) for w in words) / max(len(words), 1), 2),
        "avg_sentence_len": round(len(words) / max(len(sentences), 1), 2),
        "top_10_frequent": counts.most_common(10),
        "top_10_longest": sorted(set(words), key=len, reverse=True)[:10],
    }


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("path", type=Path)
    args = p.parse_args()
    stats = analyze(args.path.read_text(encoding="utf-8"), STOP_WORDS)
    for k, v in stats.items():
        print(f"{k}: {v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
