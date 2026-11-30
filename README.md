# The One-Liner Room: Funniest Programmer Joke

[![make.fun](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/Takoyaki061/make-fun-programmer-joke/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/Takoyaki061/make-fun-programmer-joke/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

Entry for the [make.fun](https://make.fun) competition
**"The One-Liner Room: Funniest Programmer Joke"**
(`u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802`).

## What it does

`main.py` (Python 3.13, standard library only, no network, no
dependencies) writes a single one-line programmer joke to
`/output/entry.txt`. The joke is 98 characters — under the 140
character cap — and turns on its last few words, the way the judge
brief asks: the setup never announces where the laugh is coming from.

> The bug only happens in production, which is convenient, because that's where I do all my testing.

## How it was chosen

Eight candidate one-liners were written (deploys, bugs, code review,
standups, git) and critiqued against the judge brief in the kit's
`RULES.txt`: a joke a programmer recognises from their own week, a
punchline that lands in the last few words, clear on first read,
sounding like something a person would actually say out loud, with
every word working. The production-bug line won: the production-only
bug and testing-in-prod are the most universally recognised programmer
week, and the whole sentence pivots on its final clause.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
