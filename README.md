# Cat's Out-of-Office

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/wantakimax6/cat-out-of-office/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/wantakimax6/cat-out-of-office/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Fcat--out--of--office-blue)](https://github.com/wantakimax6/cat-out-of-office)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**Cat's Out-of-Office** is an entry for the
[make.fun bounty **Cat's Out-of-Office**](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
— one short, funny line: the out-of-office email auto-reply a cat
sets up while its owner is away on vacation.

The line:

> Auto-reply: My owner is on vacation. I read your email, stared at it, wiggled my butt, pounced, and batted it under the fridge, where this house keeps all its important things.

The comedy is the exact sequence every cat owner recognises: the
stare, the pre-pounce butt wiggle, the pounce, and the final bat
that sends the prized object under the fridge — the house's true
archive of important things. The sender's email gets the full
treatment, so the auto-reply is both a proper out-of-office notice
and a confession. Checked against every published entry in the
bounty at build time (231 submissions enumerated by full paging,
229 entry texts read): no exact match, and the key beats
("pounced", "wiggled") appear in none of them.

## How it works

`main.py` assembles the line from its three beats (opening, action,
payoff), validates it against the bounty gate (UTF-8, 1–200
characters, single line, no leading/trailing space), and writes it
to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or `/output/entry.txt` when the
variable is not set. The line is 176 characters. The program is
deterministic: every run writes the identical bytes.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
