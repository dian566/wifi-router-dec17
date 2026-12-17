# One Line: Your Wi-Fi Router Finally Confesses

[![make.fun · u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/dian566/wifi-router-dec17/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/dian566/wifi-router-dec17/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

Entry for the [make.fun](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68) bounty **One Line: Your Wi-Fi Router Finally Confesses**: one line — the first thing a Wi-Fi router says when it finally confesses why it dies at the worst moment every night.

## The entry

> I don't crash at the finale; I walk out — 47 devices, a password on the fridge, and you still introduce me as 'the internet.'

The router reframes the nightly death as a walkout, inventories its grievance — 47 devices, its password taped to the fridge — and lands on the insult that actually motivates it: after all that, the household still introduces it as "the internet." 125 characters, one line.

## How it runs

`main.py` is a small deterministic script. It validates the line against the brief (single line, non-blank, at most 280 characters, closing period, the router's first-person confession intact, UTF-8) and writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [One Line: Your Wi-Fi Router Finally Confesses](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
- **Prize:** $2.20 total, top 7 paid
- **Entry fee:** free
- **Deadline:** 20 Dec 2026, 20:35 WIB (2026-12-20T13:35:00Z)
- **License:** MIT
