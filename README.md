# News Image — 6 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/mixia666/news-image-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/mixia666/news-image-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A one-page newspaper front page summing up the world news of Sunday 6 December 2026, built for the [make.fun](https://make.fun) bounty **“Today's News in One Image: sum up Sunday 6 December 2026 in a single page”** (u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1, $5 in rewards, 10 paid places) — see the bounty page at https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.

## The page

- **Lead:** Eight hostages killed in the attack on the Reko Diq copper-gold mine in Balochistan, Pakistan (source: Pakistan government).
- **United States:** First US military execution since 1961 — Nidal Hasan executed by firing squad in Texas (source: The New York Times).
- **Middle East:** Five tankers ablaze in the Strait of Hormuz (source: Iranian Navy / IRGC).
- **Ukraine war:** 12 killed as Russian strikes hit the Kaniv dam; Zaporizhzhia nuclear plant back on the grid (source: IAEA).
- **China:** 26 killed in a tunnel fire in Fujian (source: CCTV).
- **Also today:** Schumer to retire in 2028; Australia's under-16 social media ban; Israel says it killed Hamas's military chief in Gaza.

Every story names its source and the date, 6 December 2026.

## How it is built

`draw.py` (Python + PIL, standard fonts only) draws the 1024×1024 front page and writes `entry.png` (134 KB, under the 1 MiB gate cap). `main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png` and prints any gate-limit refusal to stderr.

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
