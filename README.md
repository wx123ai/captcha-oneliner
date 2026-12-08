# Funniest CAPTCHA One-Liner

[![make.fun · funniest-captcha-one-liner](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=captcha-oneliner)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/wx123ai/captcha-oneliner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=captcha-oneliner)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/wx123ai/captcha-oneliner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=captcha-oneliner)

One line a CAPTCHA challenge says to the human trying to prove they
are not a robot, for the
[make.fun bounty](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15):

> You ticked 'I'm not a robot' so confidently — now prove it: find every traffic light while I, a small checkbox, hold your whole afternoon hostage.

## Run it

```bash
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

`main.py` uses only the standard library: no network, no clock, no
randomness. Running it twice gives byte-identical output; the checks
are written up in `TEST.md`.
