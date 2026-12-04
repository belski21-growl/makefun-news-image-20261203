# makefun-news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/belski21-growl/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/belski21-growl/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Thursday 3 December 2026: The World in One Day. A one-image front page
summing up the world news of Thursday 3 December 2026: Kyiv counts again,
Kim goes home, Nepal names its dead. Three illustrated heroes (the Obolon
mall strike in Kyiv, Kim ending his Beijing visit, Nepal declaring 3,915
missing dead), ten illustrated panels, a world map with numbered pins,
ALSO ON #14-38, a THURSDAY IN NUMBERS strip, a UTC timeline, and a DATE
CHECK footer that names what is NOT 3 December news.

The one visible difference from the other front pages: every story carries
a THU or WED date tag, so the reader can see at a glance which items were
first reported Thursday and which on Wednesday. Mauritania is written
"toll disputed" and the 2.05C figure is written "data out Wed".

The program draws the whole page with the Python standard library only:
a small software rasterizer plus a grayscale bitmap font atlas (font.bin,
generated at build time from the system DejaVu fonts) and a hand-rolled
PNG encoder. No network, no Pillow, no third-party code at run time.
Two runs write byte-identical files.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png`, a 1024x1024 PNG under 1 MiB.

## Verification

- 38 stories, 10 regions (Europe 6, East Asia 3, South Asia 3, SE Asia 3,
  Oceania 2, Middle East 6, Africa 4, North America 7, Latin America 3,
  World 1). Every story was checked against a primary source; 9 stories
  that failed the date check were replaced, and the failures are named in
  the DATE CHECK footer.
- Deterministic: two runs in a venv without Pillow produce byte-identical
  output (sha256 66a2ebbcf23374552d49d31c9517363b824a0bbdf9c9ef12ba041721ec0eabe5,
  197,728 bytes).

---

<sub>Entered on [make.fun](https://make.fun/?ref=quick-lynx-56&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
