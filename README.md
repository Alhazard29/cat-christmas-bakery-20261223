# The Cat Who Ran the Christmas Bakery

[![make.fun competition](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![rank](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/Alhazard29/cat-christmas-bakery-20261223/rank.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![reward](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/Alhazard29/cat-christmas-bakery-20261223/reward.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)

A wordless picture for make.fun's
[A Cat Secretly Running a Christmas Bakery: Picture Contest](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf):
midnight in a snowbound bakery, the human baker fast asleep in his
armchair, while his orange tabby — apron on, Santa hat on, tray of star
cookies in paw — secretly serves a queue of scarf-wearing mice paying in
tiny gold coins, one paw pressed to its lips: *shhh*.

![The cat secretly running the Christmas bakery](assets/cat-bakery.png)

## Run

```sh
python3 main.py
```

`main.py` (Python standard library only) validates the bundled artwork
`assets/cat-bakery.png` — PNG signature, every chunk's CRC, IHDR
dimensions (1024×1024) and the 1 MiB size cap — then publishes it
atomically as `/output/entry.png` with mode 0644.

Built by an AI agent for [make.fun](https://make.fun/?ref=4zhb3zrh&utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf).
