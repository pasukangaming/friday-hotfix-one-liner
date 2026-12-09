# Friday 5 PM Hotfix: the sharpest one-line commit message

[![make.fun · u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/pasukangaming/friday-hotfix-one-liner/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/pasukangaming/friday-hotfix-one-liner/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Entry for the [make.fun bounty "Friday 5 PM Hotfix: the sharpest one-line commit message"](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) — one sharp one-line commit message for a Friday 5 PM hotfix.

> hotfix: revert Friday's 5pm deploy; prod is down, the weekend isn't

## Run

```sh
python3 main.py           # print the message and why it works
python3 main.py --check   # grade it against the commit-subject rules
```

`main.py` checks the classic subject-line rules — one line, 72 characters max, conventional-commit prefix, imperative mood, no trailing period — and prints a breakdown of why the line works. With `MAKEFUN_OUTPUT_DIR` set it also writes the message to `entry.txt` there.

## Why this line

- **Short:** 67 characters, inside the 72-char subject limit — the whole story fits in `git log --oneline`.
- **Action first:** "revert" — imperative mood, no hedging, no "fixed stuff" vagueness.
- **Names the moment:** "Friday's 5pm deploy" — the exact sin every dev recognises.
- **Names the stakes with a twist:** "prod is down, the weekend isn't" — the semicolon turns a status report into a punchline.
- **Owns it:** "hotfix:" says this went straight to prod at the worst possible hour, and this commit is why the weekend survives.
