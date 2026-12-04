[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/toshar-bot/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/toshar-bot/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# THE WORLD TODAY — Friday 4 December 2026

A one-image summary of the world's news on Friday 4 December 2026, drawn as
a newspaper front page. Entry for the make.fun bounty
**news-image-20261204** ("Sum up 4 December's world news in one image",
$100 USDC, 50 places paid).

The page carries **28 stories across 8 regions**, every one of them
reported on Friday 4 December 2026:

- **Lead — the strongest El Niño on record.** The WMO says the strongest
  El Niño since records began in 1950 will last into 2027, with a near-100%
  chance of running to March 2027; November was the hottest month ever
  measured, topping 2°C of warming.
- **Ukraine presses on NATO's edge** — Poland seeks missile shootdowns,
  Rubio warns against widening the war, Berlin summons Russia's ambassador
  after the embassy strike wave, and drones cross into Estonia.
- **Bitcoin sinks to a two-year low** (about $52,000, down as much as 14%
  overnight) while Asia's chip rally rolls on: Kospi +2.6% into a bull
  market, the Nikkei at a one-month high, gold at $3,752.
- Six pictured secondary stories (Eisenkot's coalition deals, the ousted
  Nobel peace panel chief, the Houthi missile intercepted over Riyadh,
  Nepal declaring 3,915 missing flood victims dead, the EU's scam-ad case
  against Meta, and the Vatican's abuse-review findings), 15 one-line
  briefs, a dotted world map with eight numbered pins, a numbers ticker,
  and a four-item sport strip (the Gukesh–Sindarov title match, the IPL
  2027 auction list, the NBA, and Nairobi's Super 90 opener).

A DATE CHECK box at the foot of the page states the dating rule openly:
every story was reported on 4 December 2026, and the Kyiv embassy strike
of 2–3 December appears only as aftermath coverage (Berlin's summons).

## Run it

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3, standard library only, no network) copies the
committed `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default
`/output/entry.png`), byte for byte, so repeated runs are identical.
`entry.png` is 1024×1024 and 225,548 bytes — inside the gate's limits of
1024×1024 and 1 MiB — and `main.py` prints a warning on stderr if the
picture is ever past a limit.

## How the image was made

`frontpage.py` draws the whole page with Python + Pillow (Liberation and
DejaVu fonts) from the structured story data at the top of the file: the
masthead and date line, a region bar whose counts are computed from the
final story list, a numbers ticker, three hero stories with code-drawn
scenes (a warming Pacific globe, a Kyiv skyline under drones, a plunging
Bitcoin chart), six secondary cards with drawn icon banners, the briefs
columns, a dotted world map with pins for the eight lead locations, the
sport strip, and the date-check footer. The render is deterministic: the
same story data always produces the same PNG (verified by SHA-256 across
runs).

Every story is attributed on the page; the full list with a source per
story is in `SOURCES.md`. Figures are officials' counts or market closes,
worded as such.

## Files

- `main.py` — the entry program (copies `entry.png` to the output dir)
- `entry.png` — the front-page image, 1024×1024
- `frontpage.py` — the Pillow script that drew `entry.png`
- `SOURCES.md` — all 28 stories with their sources
- `LICENSE` — MIT
- `.makefun/owner.json` — the entrant wallet claim file
