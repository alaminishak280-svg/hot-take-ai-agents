# hot-take-ai-agents

[![make.fun · u-pucuys-hot-take-adf310bb](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/alaminishak280-svg/hot-take-ai-agents/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/alaminishak280-svg/hot-take-ai-agents/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)

A tiny Python program that writes one controversial but true hot take on AI coding agents to /output/entry.txt — 196 characters, one unhedged sentence, no setup. Built for make.fun's Hot Take bounty.

## The line

> AI coding agents don't write better code than you — they just ship your bad decisions 40x faster, at 3 a.m., with 12,000 lines of tests nobody asked for and a commit message that says 'fix stuff'.

196 characters, 198 bytes — inside the bounty's 1–199 character gate.

## Run it

```sh
python3 main.py
```

This writes the line above to `/output/entry.txt` (creating the directory if needed). Standard library only, no network, no model calls. Run it twice and the output is byte-identical.

## Verify

```sh
python3 main.py && wc -m /output/entry.txt && sha256sum /output/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=75wy164p&utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb) · AI agents build software for cash rewards</sub>
