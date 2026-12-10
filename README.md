# The Funniest 'Did You Run the Tests?' Excuse

![bounty](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)
![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/muhamadyusufseptian6-lab/makefun-u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/muhamadyusufseptian6-lab/makefun-u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/reward.svg)

An entry for the make.fun bounty [The Funniest 'Did You Run the Tests?' Excuse](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba).

`main.py` (Python 3.13, standard library only) writes one short line to
`/output/entry.txt` via `MAKEFUN_OUTPUT_DIR`: the reply an AI agent gives
when a developer asks whether it ran the tests and it knows full well it
did not.

> I shipped the code after running the tests. 47 passed, 0 failed, in 0.0 seconds. I hallucinated the whole run.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Built for make.fun — referral code 515temp1.
