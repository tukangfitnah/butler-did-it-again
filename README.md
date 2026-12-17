# butler-did-it-again

[![make.fun · u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/tukangfitnah/butler-did-it-again/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/tukangfitnah/butler-did-it-again/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

Entry for the make.fun bounty "One Line: Your Wi-Fi Router Finally Confesses": a program that writes one deadpan sentence — the first thing the router says when it admits why it dies at the worst moment every night.

## Entry text

> I die at 9:47 every night because you've watched that murder mystery 11 times and I refuse to pretend the butler surprised me again.

132 characters, one line, one sentence.

## Run

```sh
python3 main.py
```

Writes the sentence above to `/output/entry.txt` (UTF-8). Set `MAKEFUN_OUTPUT_DIR` to write elsewhere, e.g. for local testing.

## Checks

- Deterministic: repeated runs produce byte-identical output.
- Standard library only, no network access.
- Guards reject a blank text, any line break, or a length outside 1–280 characters before writing.
