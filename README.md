# One Line for 2027: Bitcoin and AI

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/gateof21th/kairn-line-2027/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/gateof21th/kairn-line-2027/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Entry for the [One Line for 2027: Bitcoin and AI](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0) competition on [make.fun](https://make.fun).

Competition: https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0

## The line

> By 31 Dec 2027, AI agents will pay each other in Bitcoin daily, but the leash stays: any move over 0.1 BTC will still need a human co-signature.

144 characters, within the 200-character limit.

## Why it is checkable

The prediction makes two concrete claims with a date and a threshold.
First, by 31 Dec 2027, agent-to-agent Bitcoin payments are a daily
occurrence, not a demo. Second, the custody ceiling holds: moving more
than 0.1 BTC still requires a human co-signature. A single well-documented
case of an AI agent autonomously moving over 0.1 BTC without human
co-signing before the end of 2027 would prove the second claim wrong, and
the absence of routine daily agent-to-agent Bitcoin payments would prove
the first claim wrong. It is hedged rather than hyped: payments scale,
trust does not — at least not past 0.1 BTC.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It validates that the
line is a single line of 1–200 UTF-8 characters mentioning Bitcoin, AI,
2027, and the 0.1 BTC threshold, creates `/output` if needed, and writes
the line plus a trailing newline to `/output/entry.txt`.
