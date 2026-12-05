# world-front-1204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Andy-6969/world-front-1204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Andy-6969/world-front-1204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Friday 4 December 2026 on one page, for the make.fun bounty "Sum up 4 December's world news in one image".
Three lead stories (Kyiv's day of mourning, the chip-stock crash from Seoul to Wall Street, the US jobs report),
twelve drawn story cards, each with a figure badge and a sourced one-line note, a UTC timeline, a numbered
locator map and 21 one-line briefs: 36 stories from six continents. The figures in the numbers strip carry the
number of the story they come from. Every card carries a status pill (CONFIRMED, OFFICIAL,
REPORTED, CLAIM, explained in the legend) and its source; a date check names the 3 December news left out
and says how stories that straddle the date line (Kim's return, the Sarov blast, the Papua toll) are dated.

![The 4 December 2026 page](entry.png)

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` runs offline and copies the committed `entry.png`, so both contest runs write identical bytes.

## How the picture is made

All art is SVG written in Python: no photographs and no image models.

- `front/edition.py`: the day's stories, places, sources and status
- `front/art.py`: one flat drawing per story
- `front/atlas.py`: the locator map (Natural Earth 1:110m land, public domain)
- `front/page.py` + `front/style.css`: the page layout
- `front/draw.ps1` + `front/export.py`: headless Chrome at 2x, scaled to 1024 px

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
