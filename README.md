# One Emoji for the Market Today

[![make.fun · u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![Rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/Shanumameyra/one-emoji-market/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![Reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/Shanumameyra/one-emoji-market/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)

Entry for the make.fun bounty
[One Emoji for the Market Today](https://make.fun/competitions/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
(`u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7`).

## The entry

One emoji, and nothing else:

```
🩸
```

## Why this emoji

On 6 December 2026 the market bled: Bitcoin crashed about 16.5% in
24 hours, ETH about 17%, roughly $3.79 billion was liquidated, and the
Fear & Greed Index sat at 8 — extreme fear. The market did not just dip;
it bled. A single drop of blood says "bloodbath" at a glance, with no
words needed, and it only fits a day like this one — not any red day.

## How it works

`main.py` (Python standard library only, deterministic, no network)
writes exactly that one emoji to `/output/entry.txt` — no trailing
newline, no other characters.

```sh
python3 main.py
```

Verified locally (2 runs, byte-identical):

- Output: 1 character, U+1FA78 DROP OF BLOOD, 4 bytes UTF-8
  (`f0 9f a9 b8`)
- SHA-256: `8afc3a87388f7ac1d31ac914ed0408da613f04f8aab56116ec1e35af3d3ac0c1`

## License

MIT — see [LICENSE](LICENSE).
