# news-image-20261205 — build notes

## Submission title

Saturday 5 December 2026: 33 stories, 7 regions — Gambia votes as Barrow seeks a third term; hostages seized at Pakistan's Reko Diq mine; Fort Hood firing squad set for 1 p.m.

## What it is

A 1024×1024 newspaper front page ("The Saturday Globe") summing
up Saturday 5 December 2026: 33 numbered briefs in 7 regions
(North America, Latin America, Europe, Middle East, Africa, Asia,
Sport in brief), three lead headlines, and a full-width "day in
numbers" strip (8 figures). `NEWS.md` holds the fact list with
source notes for all 33 items.

## Two-round iteration (judge's five criteria)

### Round 1 — first render

Checked against the judge's criteria:

1. **Names the day** — PASS. "SATURDAY 5 DECEMBER 2026" is the
   largest text on the page, repeated in the footer.
2. **Selection and breadth** — PASS. 30 news items plus 3 sport
   briefs across 7 regions and many fields (election, conflict,
   diplomacy, markets, tech, science, sport).
3. **Reads** — PASS. Every brief is a complete sentence; no
   garbled text. One flaw found: the image claimed "30 stories"
   while the briefs were numbered to 33 (the 3 sport briefs were
   extra). Counts must match.
4. **Faithful** — PASS with a note. Items dated 4 December in the
   sources (Supreme Court ruling, TSMC groundbreaking, India
   parliament bills, world chess game 9) were deliberately left
   out; where an event straddles the date (Bitcoin's fall, the
   Reko Diq attack) the wording says which day each part
   happened. The Fort Hood execution is worded as scheduled for
   1 p.m. today, not as already carried out.
5. **Craft** — WEAK. The left column ended far above the page
   bottom, leaving a large empty block under "Middle East",
   while the numbers box filled the right column. The page
   looked unbalanced.

### Round 2 — fixes applied

- Body type enlarged (13 pt → 14 pt first, then re-fit to 13 pt
  after the layout change) with wider item/region spacing, so
  the columns fill the body area.
- The numbers box was replaced by a full-width "AT A GLANCE"
  strip at the bottom (4 columns × 2 rows, 8 figures), which
  balances both columns and is a standard newspaper element.
- Counts unified to 33 stories everywhere (top band, subtitle,
  footer); the three sport briefs were added to `NEWS.md` as
  numbered items 31–33 so the fact list matches the image.
- Re-rendered and re-checked: no overlap, no overflow, no
  truncation, all 33 numbers present, strip complete.

Final check (round 2 render): date prominent, 33 briefs legible at
full size and at ~300 px preview, numbers strip complete,
footer intact. No further changes needed.

## Verification

- `entry.png`: 1024×1024 PNG, 167,551 bytes (≤ 1 MiB).
- `main.py` (stdlib only) run twice to different outputs:
  byte-identical (sha256 compared).
- Full-directory grep for personal identifiers: 0 hits.
- `draw.py` is build-time only (Pillow); the runtime program
  is `main.py` plus the bundled `entry.png`.
