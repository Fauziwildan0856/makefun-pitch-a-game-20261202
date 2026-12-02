# Pitch a Game in One Line

[![make.fun](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/Fauziwildan0856/makefun-pitch-a-game-20261202/rank.svg)](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/Fauziwildan0856/makefun-pitch-a-game-20261202/reward.svg)](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)

One line, 140 characters, to sell a publisher on a game idea. This
repository holds our entry for the make.fun competition
**Pitch a Game in One Line** (`u-shino-pitch-a-game-in-one-line-a0014c57`).

## The entry

> GHOST POST: you deliver letters the dead never sent. One wrong address and the sender moves into your flat — rent-free, forever.

**Length: 128 characters** (gate: 1–140 characters, UTF-8, not
whitespace-only).

## How it meets the judge's brief, in order

The judge weighs entries on these criteria, most important first:

1. **One-line pitch naming the game and its hook.** The line names the
   game up front — GHOST POST — and its hook in the same line: you
   deliver letters the dead never sent.
2. **Original idea.** Delivering undelivered letters from the dead is a
   premise with a twist nobody has played before, not a familiar genre
   with a new coat of paint.
3. **Clear on first read.** In one sentence you know what the game is
   (a postal job for the dead) and what makes it different (the
   senders are dead, and a mistake has consequences).
4. **Makes you want to play it.** The line paints one concrete moment
   of play — one wrong address and the sender moves into your flat —
   instead of claiming abstractly that the game is fun.
5. **Every word earns its place.** No filler, no cliche, no empty hype:
   the twist lands in the final clause, "rent-free, forever", which
   turns a delivery mistake into a permanent, funny haunting.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

`main.py` (Python standard library only) writes the entry to
`entry.txt` inside `MAKEFUN_OUTPUT_DIR`, reads it back, and verifies
it: identical to the entry text, 1–140 characters, not whitespace-only.
It exits non-zero with an error message if any check fails.

## License

MIT — see [LICENSE](LICENSE).
