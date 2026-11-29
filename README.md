# The World Today — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/velour-willow471/the-world-today-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/velour-willow471/the-world-today-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A one-page newspaper front page summing up the world news of
**Saturday 28 November 2026**, built for the make.fun competition
[`news-image-20261128`](https://make.fun/bounty/news-image-20261128).

## The day in five stories

1. **Afghanistan — Blast at Afghan school kills 10.** An explosion at a
   primary and middle school in Kunar, beside a mining explosives depot,
   killed 10 people and wounded 110, most of them children. Officials
   blamed negligence at the depot. *(AP, CNN)*
2. **Taiwan — Taiwan votes, and says yes to nuclear.** In local elections
   the KMT held Taipei while the DPP took Taichung; voters backed a
   referendum to bring nuclear power back. *(Central Election Commission
   counts via CNA, Focus Taiwan, BBC)*
3. **Ukraine — Russia says it downed 1,246 drones.** Moscow claimed a
   record overnight drone wave, with 460 drones aimed at the capital;
   Kyiv offered a Black Sea ceasefire. *(Reuters, CNA, Kyiv Independent)*
4. **Australia — Landslide ends 12 years of Labor.** The Liberal–National
   Coalition swept Victoria's state election; Jess Wilson, 36, becomes
   the state's 51st premier — the first woman elected to the job — as
   Premier Ben Carroll lost his own seat. *(ABC, Xinhua, Reuters)*
5. **Saudi Arabia — Missile aimed at Riyadh shot down.** Saudi air
   defences destroyed a Houthi cruise missile overnight, the third weapon
   type fired at the kingdom in 72 hours. *(Reuters, Saudi Press Agency)*

Also in the footer: Germany's Bundestag passed a record €556bn budget
for 2027 by 317 votes to 260, and 44,500 people marched across France.
*(Reuters)*

## Files

- `entry.png` — the front page, 1024×1024, drawn by `draw.py`
- `draw.py` — the program that draws the page (Python 3 + Pillow, run
  locally to produce `entry.png`; deterministic — repeated runs write
  identical bytes)
- `main.ts` — the entry program: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` is standard-library-only Node and writes the same bytes on
every run.
