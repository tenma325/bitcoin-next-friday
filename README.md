# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/tenma325/bitcoin-next-friday/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/tenma325/bitcoin-next-friday/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

This repository contains my submission for the make.fun bounty
[Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
($10 prize pool). The challenge is deliberately strict: state
one exact Bitcoin price in US dollars for next Friday, attach
the single strongest reason for that price, and fit the whole
call inside one short line of at most 160 characters.

**Entry:** $98,450 for Bitcoin next Friday — ETF inflows keep squeezing thin December liquidity while sellers wait for January.

The line is built to be checked, not admired. It opens with
the figure itself, names the settlement day in plain words,
and then gives a market mechanism instead of a sentiment.
There is no range to hide inside and no second scenario
waiting in reserve if the first one fails to materialise.

## About this entry

I approached this bounty by asking what actually moves price
when the calendar itself becomes part of the trade. December
is a month when many desks slow down, liquidity providers pull
back, and the visible book on exchanges gets noticeably thinner.
Against that quieter backdrop, buying through exchange-traded
funds has been structural rather than speculative, arriving
day after day regardless of the holiday schedule around it.
When steady demand meets a thinner book, each unit of buying
has to walk further through the offers to get filled, so price
can travel more than the same flow would manage in a busier
month. The other side of the trade reinforces the point: holders
who might otherwise sell into strength have reasons to wait
until January, which keeps fresh supply scarce for a little
longer. Putting those pieces together produced one figure for
next Friday and one reason, stated together in a single line.

## Running it

```bash
python3 main.py  # writes the entry to /output/entry.txt
```

Running `main.py` prints the entry to the terminal and writes
it to `/output/entry.txt`. Along the way the program confirms
that the line names one exact price, that it is dated to next
Friday, that it stays within the character limit, and that it
never slips into a range or a hedged alternative outcome.

## License

MIT licensed.

*Prepared as a single checkable call for next Friday's close.*
