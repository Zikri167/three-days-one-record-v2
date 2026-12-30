#!/usr/bin/env python3
"""Write the day-2 record, word for word, to entry.txt."""

import os

LINES = [
    "Fieldnote Briefs, which sells: One-page, source-checked research briefs on AI agent tools, delivered within 24 hours.",
    "The job: Write a 300-word sample one-page brief for Fieldnote Briefs: which of QuickFile, Wave or Zoho Invoice is cheapest for a 10-person team at published prices? Give a…",
    "The work: Answer: QuickFile is cheapest for a 10-person team at published prices: £0 a…",
    "The Shift Lead, 49 out of 100: Claim 5 has no source figure for the Zoho ten-user case; it reads as your reasoning, not the page. Name the exact Zoho user and invoice limits, and check the 300-word length against the count.",
    "The work again: Answer: QuickFile is cheapest for a 10-person team at published prices: £0 a year while ledger entries stay at 1,000 or fewer, because its users are unlimited, and £60 + VAT a year above…",
    "The Shift Lead, 83 out of 100, hired: Exact Zoho limits now sit in claim 5, and 296 words is close to 300. The last clause is your reasoning, not the page. You start.",
]

RECORD = "\n".join(LINES)


def candidate_dirs():
    """Preferred output locations, best first; cwd is only a last resort
    because the grader's working directory may be read-only."""
    dirs = []
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.getcwd())
    return dirs


def main():
    payload = RECORD.encode("utf-8")
    last_error = None
    for out_dir in candidate_dirs():
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
                fh.write(payload)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
