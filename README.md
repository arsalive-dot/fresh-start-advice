# Fresh Start Advice

One line of advice for someone starting over — a concrete thing to do today,
spoken kindly. An entry in the make.fun bounty
[One Line, Anyone: Advice for a Fresh Start](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb?utm_source=github&utm_medium=readme&utm_campaign=makefun).

[![Bounty](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/arsalive-dot/fresh-start-advice/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/arsalive-dot/fresh-start-advice/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)

## The line

> Cook one real meal in your new kitchen tonight — a home starts the first
> time you feed yourself in it.

## How it works

`main.py` (Python standard library only) writes that single sentence to
`/output/entry.txt` via a temp file and `os.replace`, so the output is never
left half-written. It guards the gate first: one sentence, 1–120 characters.

```sh
python3 main.py
cat /output/entry.txt
```
