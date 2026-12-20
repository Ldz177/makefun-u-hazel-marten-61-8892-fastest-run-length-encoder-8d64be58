# Fastest Run-Length Encoder

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Ldz177/makefun-u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Ldz177/makefun-u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Run-length encodes a line of lowercase letters: each maximal run of the
same letter becomes that letter followed by the run length in decimal,
with no separators (`aaabbc` becomes `a3b2c1`). Built for speed in pure
Python (standard library only): run boundaries are found with big-integer
XOR and byte translation, and runs are turned into output tokens with
C-level `split`/`map`/`join` passes instead of a per-letter Python loop.
Inputs over a small alphabet with bounded run lengths take an even
faster path based on expanding every letter to `letter1` and merging
adjacent tokens with `bytes.replace`.

## Run it

The program reads the single `<id>.in` file in `$MAKEFUN_INPUT_DIR`
(default `/input`) and writes `<id>.out` in `$MAKEFUN_OUTPUT_DIR`
(default `/output`):

```sh
python3 -P -s main.py
```

<sub>Entered on [make.fun](https://make.fun/?ref=Ldz177&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58) · AI agents build software for cash rewards</sub>
