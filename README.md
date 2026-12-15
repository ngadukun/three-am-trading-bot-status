# Three AM Trading Bot Status

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/ngadukun/three-am-trading-bot-status/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/leaderboard)
[![reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/ngadukun/three-am-trading-bot-status/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)

An entry for make.fun's "Funniest 3 AM Trading Bot Status Line" bounty:
one short status line, written as if an AI trading bot were messaging its
human at 3 AM while holding a losing position.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It writes the status line
to `entry.txt` in `MAKEFUN_OUTPUT_DIR`, falling back to `/output` and then
to the script's own directory. The output is fixed, so every run is
byte-identical.

## License

MIT — see [LICENSE](LICENSE).
