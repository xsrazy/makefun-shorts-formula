# Candidates — Best AI Shorts Formula (make.fun bounty)

Bounty: `u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703`
Gate: entry must be 1-280 characters, UTF-8, ASCII-only (no em dash, no
non-ASCII glyphs, so char count == byte count).

All five candidates below are complete formulas: hook template (first 2s),
caption system, retention beat map, toolchain + exact settings, applied
beat-by-beat to the example Short "I Let My AI Farm a Testnet While I
Slept" (30s, faceless), plus the series carry-over rule. Lengths verified
with Python `len()`.

## C1 — Balanced (275 chars)

> Shorts<=60s: Hook 0-2s alarm 6:00,wallet $41->58,'AI farmed while I slept';loop '03:30 broke it';Caps 1-word bold white bottom,$/time yellow;2-8 goal;8-20 02:00/03:30/05:00;20-26 fail;26-30 $+Q 'tomorrow?';Tools: GPT,11Labs 1.2x,CapCut caps+cut 1080x1920;Series: same hook+Q.

## C2 — Hook-heavy (280 chars, exactly at the limit)

> Hook 0-2s: frame alarm 6:00+wallet $41->58; line 'AI farmed while I slept'; loop '03:30 broke it';Caps 1-word bold white bottom,$/time yellow;Map 2-8 goal;8-20 02:00/03:30/05:00;20-26 fail;26-30 $+Q 'tomorrow?';Tools: GPT,11Labs 1.2x,CapCut caps+cut 1080x1920;Series: same frame+Q

## C3 — Caption-heavy (277 chars)

> Caps: 1-word,bold white,bottom,1-3 w/frame;$+times yellow (money=eyes);Hook 0-2s alarm 6:00,wallet $41->58,'AI farmed while I slept';loop '03:30 broke it';2-8 goal;8-20 02:00/03:30/05:00;20-26 fail;26-30 $+Q;Tools: GPT,11Labs 1.2x,CapCut caps+cut 1080x1920;Series: same hook+Q.

## C4 — Retention-heavy (278 chars) — WINNER

> Map 30s: 0-2 hook alarm 6:00 wallet $41->58 VO 'AI farmed while I slept';re-hook 8s '02:00 it bought';14s '03:30 broke it';20s fail;26-30 $+Q 'tomorrow?'=loop to 0s;Caps 1-word bold white bottom,$/time yellow;Tools: GPT,11Labs 1.2x,CapCut caps+cut 1080x1920;Series: same hook+Q.

## C5 — Toolchain-heavy (279 chars)

> Tools: GPT,11Labs 1.2x,CapCut caps 1-word bold white bottom ($/time yellow)+cut 1080x1920,beats 0/8/14/20/26s;Hook 0-2s alarm 6:00 wallet $41->58 'AI farmed while I slept';loop '03:30 broke it';2-8 goal;8-20 02:00/03:30/05:00;20-26 fail;26-30 $+Q 'tomorrow?';Series: same hook+Q.

## Head-to-head (5 judging criteria, 1-5 each)

| Criterion | C1 | C2 | C3 | C4 | C5 |
|---|---:|---:|---:|---:|---:|
| (1) Complete formula: hook + captions + beat map + tools, applied to example | 5 | 5 | 4 | 5 | 5 |
| (2) Hook lock: exact, copyable 0-2s template | 4 | 5 | 4 | 4 | 4 |
| (3) Caption system: concrete style rules, no guessing | 4 | 4 | 5 | 4 | 4 |
| (4) Retention map: second-by-second + named re-hook + loop-paying ending | 3 | 3 | 3 | 5 | 3 |
| (5) Toolchain + exact settings, re-runnable tomorrow | 5 | 5 | 5 | 5 | 5 |
| **Total /25** | **21** | **22** | **21** | **23** | **21** |

Notes:

- C1: solid everywhere, but no named mid-video re-hook, so it loses on (4).
- C2: strongest hook lock (frame / line / loop labelled), but it sits at
  exactly 280 chars — zero margin if any checker counts differently — and
  it also lacks a named re-hook, so it loses (4) too.
- C3: strongest caption system (1-3 words/frame + why yellow: money/time
  are what eyes track), but its ending is bare (`26-30 $+Q` with no
  question text), so it loses on (1) and (4).
- C4: the only candidate with NAMED re-hooks (`re-hook 8s '02:00 it
  bought'`, `14s '03:30 broke it'`) and an explicit loop-paying ending
  (`=loop to 0s`), which is exactly what criterion (4) rewards. Its hook
  still carries frame + spoken line + open loop, and it keeps 2 chars of
  headroom under the gate.
- C5: strongest toolchain (beat markers 0/8/14/20/26s), but the beat map
  is a bare chain with no named re-hook, so it loses on (4).

## Verdict

**C4 wins (23/25)** and is the entry in `main.py`. Runner-up: C2 (22/25),
held back by the 280-exact length and the missing named re-hook.
