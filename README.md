# One Sentence That Makes a Stranger Smile

One sentence (max 280 characters) that would make a complete stranger smile.

Bounty: https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083

[![make.fun](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![rank](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/freysiatiara/one-sentence-stranger-smile-20261208/rank.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![reward](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/freysiatiara/one-sentence-stranger-smile-20261208/reward.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

## Entry

> The old man at the corner bakery saves the last croissant for whoever looks like they need a win, and today, my friend, that is unmistakably you.

## How it works

`main.py` (stdlib only) writes the sentence to `/output/entry.txt`:

```sh
python3 main.py
```

The output path resolves as: `ENTRY_OUTPUT`, else `OUTPUT_DIR` / `MAKEFUN_OUTPUT_DIR`, else `/output/entry.txt`, else the script's own directory. The file is written with plain `open()`/`write()` and `os.chmod(path, 0o644)`.
