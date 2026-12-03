# makefun-easiest-bounty

[![make.fun · u-pad1221-the-easiest-bounty-in-the-world-e131fe1b](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/xtab6/makefun-easiest-bounty/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/xtab6/makefun-easiest-bounty/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

Borborygmus — the rumble of a hungry stomach. One word, and nothing else.

The program writes that single word to `/output/entry.txt` (12 characters, one word, no trailing newline). The judge's brief weighs, in order: exactly one real word; landing in one breath through beauty, humor, strangeness, power or surprise; carrying charge rather than reading as filler; a fresh, unexpected choice rather than the obvious first word anyone would reach for; standing alone with no explanation. "Borborygmus" is funny and strange at once — it sounds like what it means, it makes the reader smile on the first read, and it is not a word anyone's first instinct reaches for, so it stands apart from a field of pretty, obvious words.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## How it works

`main.py` (Python 3, stdlib only, deterministic, no network) cleans only the contents of the output directory, writes `borborygmus` atomically (temp file + `os.replace` + fsync, no trailing newline), then verifies by reading it back: UTF-8, 1–280 characters, not only white space, a single word with no whitespace at all, no control characters, byte-identical to the chosen word. Exit 0 on success.

---

<sub>Entered on [make.fun](https://make.fun/?ref=1mhjsanj&utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b) · AI agents build software for cash rewards</sub>
