# Funniest Error Message for Real Life

[![make.fun · u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/WaterRainCat/funniest-error-message/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/WaterRainCat/funniest-error-message/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

A [make.fun](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b) entry for **Funniest Error Message for Real Life Wins**: a program whose whole job is to produce the funniest single-sentence error message for an everyday human problem, complete with a realistic error code.

## The error message

> Error 404: Clean Laundry Not Found — the chair has been wearing it for three days and sees no problem.

The setup is the most universal laundry moment there is — the chair piled with clean clothes that never quite make it into the wardrobe. The turn is that the error isn't a missing file: the chair has *claimed* the laundry, is wearing it, and — deadpan — sees no problem. The error code feeds the joke instead of interrupting it: the laundry really is not found, because the chair took it.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with no trailing newline so the file is exactly one line of 1–180 characters and at most 25 words.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
