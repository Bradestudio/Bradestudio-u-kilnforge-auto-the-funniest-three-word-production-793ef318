# ROLLBACK NEEDS ROLLBACK: 3-word alert, 62 chars, 1 pager, 1 CEO, 1 wedding ruined

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Bradestudio/Bradestudio-u-kilnforge-auto-the-funniest-three-word-production-793ef318/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Bradestudio/Bradestudio-u-kilnforge-auto-the-funniest-three-word-production-793ef318/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

## The entry

> Rollback Needs Rollback (the fix paged the CEO at his wedding)

62 characters, 1 line, exactly 3 words before the parenthesis.

## Why it works

The alert is recursive: the rollback itself needs rolling back, so the fix became the incident — a real outage warning that is already funny before the parenthesis. The parenthetical escalates instead of explaining: the fix paged the CEO, and the CEO is at his own wedding. One specific scene, one victim, three production-specific beats (rollback, pager, on-call escalation) in 62 of the 140 allowed characters.

## How it works

`main.py` (Python stdlib only, no network, no local imports) gate-checks the text — exactly one line, non-blank, 1–140 characters, exactly 62 characters, exactly 3 words before the parenthesis, parenthetical keeping the pager/CEO/wedding escalation — then writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), with no trailing newline, and re-reads the file to verify byte equality. Output is deterministic and byte-identical across runs.

```sh
python3 -P -s main.py
```
