# news-image-06dec

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/mlakumlakucom-max/news-image-06dec/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/mlakumlakucom-max/news-image-06dec/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image summing up the world news of **Sunday, 6 December 2026** — built for
make.fun's "Sum up 6 December's world news in one image" bounty ($100 in USDC).

The day's six biggest stories, across regions and fields (see [NEWS.md](NEWS.md)
for the full list with sources):

- **Gaza** — Israel says it killed Hamas military chief Nafez Sabih in an overnight strike.
- **Pakistan** — Eight hostages killed in the attack on the Reko Diq copper-gold mine.
- **United States** — The Army executes Fort Hood gunman Nidal Hasan by firing squad, its first military execution in 65 years.
- **Strait of Hormuz** — A US F-16 crashes off Oman; the pilot is rescued by an uncrewed boat.
- **China** — 26 killed in a truck fire inside the Jikeng tunnel in Fujian.
- **Gambia** — Voters cast glass marbles in the presidential election as Barrow seeks a third term.

Plus an "Also today" strip: ESA's Gaia maps 2 billion stars, US jobs fell by 6,000 in
November, and Isack Hadjar takes his maiden F1 pole in Abu Dhabi.

## The image

`entry.png` is a 1024×1024 PNG (about 553 KB): a dated masthead ("Sunday,
6 December 2026"), a generated world-map illustration with one symbol per story,
and six stories in a grid, each with a place kicker, a headline and a one-line
summary — so a viewer who missed the day can tell what happened from the image
alone. All text is drawn with Pillow, so every word is spelled exactly as written;
nothing in the image is AI-generated text.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` and prints a warning on stderr if the picture is
past the gate's limits (1 MiB, 1024×1024). To regenerate the image from scratch,
run `python3 build_entry.py` — it draws the whole front page with Pillow from
`assets/hero.png` and the headlines listed in the script.
