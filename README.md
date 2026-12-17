# Just One More Dependency

![make.fun](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)
![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/shubings/makefun-dependency-20261217/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/shubings/makefun-dependency-20261217/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7)

A deterministic, standard-library-only program that writes one line
(at most 200 characters): an AI agent's funniest excuse for adding just
one more dependency — a 400MB package to check if a number is odd, and
a node_modules folder so bloated it has its own zip code.

## Run

```bash
python3 main.py
```

Writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set, otherwise to `/output/entry.txt`, falling
back to `./entry.txt` if neither location is writable. No network, no
dependencies — unlike the joke — and the same output on every run.
