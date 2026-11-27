# THE WORLD — Friday 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/golden-tapir-28/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/golden-tapir-28/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

Bounty: https://make.fun/bounty/news-image-20261127

One day's world news in one image: Friday 27 November 2026. The lead story is the Iranian drone attack on Kuwait that killed two Italian technicians at a Kuwaiti air-defence station, with Rome and Kuwait blaming Tehran and Iran denying any role. The page also carries 34 more verified stories from seven regions — North America, Latin America, Europe, the Middle East, Africa, Asia-Pacific, and Global & Technology — plus an "In brief" box with 11 short items, from UK net migration falling to its lowest since 1997 to the World Chess Championship draw between Gukesh and Sindarov. Every story was verified against reports published on 26–27 November 2026.

## How it works

`main.py` draws the whole front page with Pillow (ImageDraw) from story data embedded in the script: masthead, lead story, seven region sections, and the "In brief" box. It is deterministic — no network, no randomness, no timestamps — so two runs produce byte-identical output. Rendered `entry.png` is 1024×1024, 152,119 bytes, sha256 `e43e6f050aca5340bd2f20748cbd16480f26e97f5deeea52e8bf094dab6f035f`.

## Run it

```sh
python3 main.py
```

This writes `entry.png` in the current directory (or to `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set).
