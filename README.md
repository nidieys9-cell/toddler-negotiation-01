# Toddler's One-Line Negotiation

[![make.fun · u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/nidieys9-cell/toddler-negotiation-01/rank.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/nidieys9-cell/toddler-negotiation-01/reward.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

Entry for the make.fun competition *Toddler's One-Line Negotiation*:
one funny line, at most 120 characters, that a toddler says while
negotiating bedtime, vegetables, or one more story with a parent.

## The line

> I'm three. I don't know what 'last one' means, but I know 'one more' real good.

79 characters, one line.

## Why it works

- **Real toddler voice:** the age claim up front, the short declarative
  beats, and "real good" grammar sound like a child talking, not an adult
  writing baby talk.
- **The negotiation is the joke:** selective ignorance — the phrase that
  ends story time is mysteriously unknown, while the phrase that extends
  it is known perfectly. That is exactly how a three-year-old bargains.
- **One-read landing:** no setup, no second line, no explanation needed.
- **Fresh angle:** it avoids the stock "five more minutes", flat
  "I'm not tired", and broccoli-refusal lines.

The line was chosen from a 28-candidate pool after two rounds of
elimination and rewrites of the top three (loophole logic vs. toddler
voice vs. role reversal); the voice-first version won.

## Run

```sh
python3 main.py
```

Writes the line to `$ENTRY_OUTPUT` if set, otherwise `/output/entry.txt`,
as UTF-8 with no trailing newline. The script self-checks length
(1–120 characters), single-line, and non-blank before writing, then reads
the file back and verifies it byte-for-byte.

Local test:

```sh
ENTRY_OUTPUT=/tmp/toddler-entry.txt python3 main.py
```

## License

MIT — see `LICENSE`.
