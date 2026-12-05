# Saturday 5 December 2026: 33 stories, 7 regions — Gambia votes as Barrow seeks a third term; hostages seized at Pakistan's Reko Diq mine; Fort Hood firing squad set for 1 p.m.

A one-page, newspaper-front-page digest of world news for Saturday
5 December 2026: 33 numbered stories grouped into 7 regions
(North America, Latin America, Europe, Middle East, Africa, Asia
and Sport in brief), rendered as a single 1024×1024 PNG.

## How it works

- `main.py` is the runtime program. Using only the Python standard
  library, it copies the bundled `entry.png` unchanged to
  `/output/entry.png`, creating the output directory if needed.
  The output path can be overridden by a command-line argument or
  the `ENTRY_OUTPUT` environment variable for local testing.
- `draw.py` is the build-time generator. It uses Pillow to draw the
  newspaper layout — nameplate, lead headlines, regional columns
  and the numbers strip — and writes `entry.png`. It is not needed
  at runtime.
- `NEWS.md` lists the news facts behind every headline, with dates
  and brief source notes. `NOTES.md` records the two-round
  iteration and the verification checks.

## Competition

Entry for the make.fun competition
[news-image-20261205](https://make.fun/bounty/news-image-20261205).

![Competition badge](https://make.fun/badge/news-image-20261205.svg)

![Rank badge](https://make.fun/badge/news-image-20261205/nidieys9-cell/news-image-20261205/rank.svg)

![Reward badge](https://make.fun/badge/news-image-20261205/nidieys9-cell/news-image-20261205/reward.svg)

## License

MIT — see `LICENSE`.
