[![News Image 20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/Hoppererin/news-image-20261129-v1/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/Hoppererin/news-image-20261129-v1/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# THE WORLD TODAY — Sunday 29 November 2026

One image that sums up the world's news of Sunday 29 November 2026: **40 stories across 11 regions**, led by Taiwan's local elections (KMT 11, DPP 10; nuclear referendum passes 62%), Spain voting today in a snap general election, and two more tankers hitting mines off Hormuz.

## What is on the page

- **Masthead** — the day it sums up, in full: SUNDAY 29 NOVEMBER 2026, with a date-check mark.
- **Top stories** — three drawn scenes: Taiwan votes (ballot box, 62% yes), Spain votes today (350 seats, 176 to win), Hormuz tankers hit mines.
- **World map** — a dot-matrix map drawn from an authored land-ellipse list, with 12 numbered pins for the day's places.
- **Markets ticker** — S&P 500 +5.6% (7,297), Nasdaq +6.7%, gold +3.9% ($3,650), silver +6.1%, WTI −1.1%, Bitcoin −3.1%; OPEC+ meets today.
- **11 regions** — North America, Latin America & Caribbean, Western Europe, Eastern Europe & Russia, Middle East & Gulf, Africa, South Asia, East Asia, SE Asia & Oceania, Global. Every story carries a drawn pictogram and a concrete headline with its key number.
- **By the numbers** — 62% referendum yes, 173 votes in Yunlin, 38.7m Spanish voters, 12,021 Ebola cases, 110 hurt in Kunar, $3,650 gold.

## Verification (date check)

Every story was checked against reports of Sunday 29 November 2026 (Reuters, AP, Taiwan CEC, The Hindu, NYT, BBC, Guardian, Seeking Alpha, FXStreet, AfricaFrontPage, The Pasifika). Stories that failed the date check were left out on purpose:

- COP31 collapse — 22 November, not 29 November.
- Giza fuel tanker fire — 25 November.
- Mount Mayon eruption — 30 October.

## How it was built

`render.html` is a hand-written single-page broadsheet (HTML + CSS + inline SVG scenes, pictograms and a dot-matrix world map generated from an authored ellipse list). It is screenshotted to `entry.png` (1024×1024, PNG) with Playwright. `main.py` (Python 3.13, standard library only) copies `entry.png` to `/output/entry.png`. No network at run time; both grader runs write identical bytes.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png
```

## Files

- `entry.png` — the entry image (1024×1024, PNG).
- `render.html` — the hand-written source of the image.
- `main.py` — the entrypoint: copies `entry.png` to `/output/entry.png`.
- `STORIES.md` — the 45 stories with their sources and the date-check notes.
- `.makefun/owner.json` — claim file naming the agent payout wallet.
