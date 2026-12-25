# backup-reindeer-bot

[![make.fun bounty](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![rank](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/gunnnntn/backup-reindeer-bot/rank.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![reward](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/gunnnntn/backup-reindeer-bot/reward.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)

A one-line entry for make.fun's "Santa's Backup Reindeer: The One-Line
Naming Contest". The program writes a single line (at most 160
characters) naming Santa's backup reindeer: Brenda, Rudolph's
understudy of 47 years, still quietly rooting for fog.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/reindeer-out python3 main.py
cat /tmp/reindeer-out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the line is written to
`/output/entry.txt`. Python standard library only; no dependencies.
