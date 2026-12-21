# 成良歐夫語錄

Trilingual Peing Q&A: 原文, 吳語播音體, 粵語.

## Setup

```shell
git submodule update --init --recursive
```

Wu language rules live in [`submodules/goetsuese-siauzy-skills`](submodules/goetsuese-siauzy-skills). Read that pack, then [`STYLE.md`](STYLE.md).

## Build

Render the ink flag, rebuild one chapter file per question-answer pair, then compile the book twice so the index settles:

```shell
python3 scripts/render_flag.py
python3 scripts/write_wu_lexicon.py
python3 scripts/build_trilingual.py
xelatex -output-directory=out narihato-orfu-analects.tex
xelatex -output-directory=out narihato-orfu-analects.tex
```

`scripts/build_trilingual.py` reads the Siauzy mapping from `/Users/bon/Documents/goetsuese/goetsu-siauzy-mapping/mapping/goetsu-siauzy.json`.

Cover, from the `cover/` directory:

```shell
python3 ../scripts/render_flag.py
xelatex -output-directory=out cover.tex
```

The ink flag source is [`pics/goetsu-flag-ink.svg`](pics/goetsu-flag-ink.svg). XeLaTeX includes the generated `out/goetsu-flag-ink.pdf`.
