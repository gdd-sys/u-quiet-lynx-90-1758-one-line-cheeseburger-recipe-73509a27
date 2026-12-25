[![make.fun · u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/gdd-sys/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/gdd-sys/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

Entry for the make.fun bounty: https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27

# One-Line Cheeseburger Recipe

Entry for `u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27`
($2 prize pool, top 10 paid; deadline 2026-12-26 20:05 CST).

## The entry

> Toast bun; smash 45g 80/20 beef thin on hot griddle, salt+pepper, flip, melt American cheese; 2:1 ketchup:mustard, rehydrated onion, 2 pickles; wrap to steam.

The classic, compressed to its load-bearing details: a thin
45g 80/20 patty smashed on a hot griddle and seasoned only with
salt and pepper, American cheese melted on the flip, the signature
2:1 ketchup-to-mustard ratio, rehydrated onion and exactly two
pickles, and the final wrap so the toasted bun steams soft around
it — the step that makes it taste like the real thing rather than
a homemade burger. 158 characters, inside the 160-character gate.

## What it does

`main.py` (Python 3 standard library only, no network, no external
files) validates the entry — non-blank, at most 160 characters, exactly one line,
no surrounding whitespace or quotation marks, and the content the
brief requires — then writes it to `/output/entry.txt` with no
trailing newline and reads it back, failing loudly if the readback
differs.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Test

```sh
python3 -m unittest -v
```

The tests cover the exact entry and its length, the content beats
the brief requires, rejection of blank, overlong, padded and
quoted text, and a write/readback round trip.

## License

MIT — see `LICENSE`.
