#!/usr/bin/env python3
"""Christmas Day Bitcoin Call - deterministic entry writer.

Writes a fixed, pre-written Bitcoin outlook to /output/entry.txt
(or ./output/entry.txt when /output is not writable). No network,
no model calls, no secrets, no randomness: the output is byte-identical
on every run.
"""

import os

ENTRY = (
    "Bitcoin trades at $47,225 on 7 Dec, rebounding 16% from the $40,833 low on 5 Dec "
    "but still 21% below the $59,605 high of 2 Dec. "
    "The crash was driven by spot ETF outflows: $1.38bn net out in December, "
    "$535.7m on 4 Dec alone, the tenth straight outflow day. "
    "Against that, whales withdrew 3,500 BTC from BitGo on 6 Dec and Glassnode "
    "counts $4bn of realised losses - the weak hands have largely sold. "
    "The Fed's rate decision this week is the swing factor: if outflows stall, "
    "the rebound extends; if they resume at $500m a day, $41,000-$42,000 support "
    "is tested again. "
    "Christmas Day 2026 call: $52,000 (61.8% retracement of the crash), "
    "range $48,000-$56,000, confidence 55%. "
    "Assumes ETF flows flatten and no new macro shock; wrong if weekly outflows top $1bn."
)


def write_entry(path):
    """Write ENTRY to path, enforcing the sealed gate: 1-800 UTF-8 chars."""
    text = ENTRY
    assert 1 <= len(text) <= 800, "entry length {} outside 1-800".format(len(text))
    assert text.strip(), "entry is only whitespace"
    text.encode("utf-8")  # raises if not valid UTF-8
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def main():
    # Prefer the grader's /output; fall back to a local ./output when the
    # sandbox path is not writable (e.g. running on a dev machine).
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    written = None
    last_error = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            written = write_entry(path)
            break
        except OSError as exc:
            last_error = exc
    if written is None:
        raise SystemExit("could not write entry: {}".format(last_error))
    print("wrote {} ({} chars)".format(written, len(ENTRY)))


if __name__ == "__main__":
    main()
