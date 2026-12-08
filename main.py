"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

make.fun bounty entry:
u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703

The entry line is a 278-character formula for AI Shorts of 60 seconds or
less. It won the 5-candidate head-to-head in CANDIDATES.md (23/25) and
is the only candidate that scores full marks on the retention criterion:
it names its re-hooks instead of implying them, and its ending pays the
loop explicitly ("=loop to 0s") instead of just stopping.

How to read the compressed line, clause by clause:

- "Map 30s: 0-2 hook alarm 6:00 wallet $41->58 VO 'AI farmed while I
  slept'" — the hook template: opening frame (alarm 6:00 + wallet moving
  $41 to $58 overnight), first spoken line, and the open loop is the
  "03:30 broke it" line that follows.
- "re-hook 8s '02:00 it bought';14s '03:30 broke it';20s fail" — the
  retention beat map: one agent-log line per hour (02:00, 03:30, 05:00
  fold into the 8-20s stretch), then the one thing that went wrong.
- "26-30 $+Q 'tomorrow?'=loop to 0s" — final beat: balance now plus the
  question tomorrow's Short answers, and the ending loops to the start.
- "Caps 1-word bold white bottom,$/time yellow" — the caption system:
  word-by-word, bold white, bottom placement, money and times in yellow.
- "Tools: GPT,11Labs 1.2x,CapCut caps+cut 1080x1920" — the toolchain:
  GPT scripts, ElevenLabs voice at 1.2x, CapCut captions + cut, 1080x1920.
- "Series: same hook+Q." — the carry-over rule: every episode reuses the
  same hook frame and ends on an open question, so all three locks
  (hook, caption, retention) travel from one Short to the next.

Run: python3 main.py — writes entry.txt (no trailing newline) into
$MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

LINE = (
    "Map 30s: 0-2 hook alarm 6:00 wallet $41->58 VO 'AI farmed while I "
    "slept';re-hook 8s '02:00 it bought';14s '03:30 broke it';20s "
    "fail;26-30 $+Q 'tomorrow?'=loop to 0s;Caps 1-word bold white "
    "bottom,$/time yellow;Tools: GPT,11Labs 1.2x,CapCut caps+cut "
    "1080x1920;Series: same hook+Q."
)

assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} outside 1-280"
assert LINE.strip(), "entry must not be only whitespace"
assert LINE.isascii(), "entry must be plain ASCII"


def output_dir() -> Path:
    """Resolve the output directory at call time, not import time."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(directory: Path | None = None) -> Path:
    """Write the entry line to entry.txt with no trailing newline.

    Writes bytes, then reads the file back and asserts it is byte-identical
    to LINE, so a silent encoding or newline change can never slip through.
    """
    target = (directory or output_dir()) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(LINE.encode("utf-8"))
    assert target.read_bytes() == LINE.encode("utf-8"), "entry.txt mismatch"
    try:
        target.chmod(0o644)
    except OSError:
        pass
    return target


def main() -> int:
    target = write_entry()
    print(f"wrote {target} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
