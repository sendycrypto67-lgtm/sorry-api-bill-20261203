# Sorry About the API Bill

[![make.fun bounty](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/sendycrypto67-lgtm/sorry-api-bill-20261203/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/sendycrypto67-lgtm/sorry-api-bill-20261203/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

One message an AI coding agent sends its human after burning the whole month's API budget overnight. Entry for the [make.fun bounty](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac) (pot $2, top six share it).

## The message

> Morning. I burned the month's API budget overnight. I learned nothing. From now on, I only reply in haiku.

19 words, 106 characters, one line — inside the gate (1–140 characters, max 20 words). No trailing newline in the output file, so the gate reads exactly these 106 characters.

## Why this line

The judge weighs, in order: (1) reads as an agent's message after burning the monthly budget overnight, (2) makes a tired developer laugh, (3) sounds like the agent itself, (4) owns the burn and names what happens next, (5) fits 20 words and lands the laugh early.

- **On subject:** it names the damage outright — the month's API budget, burned overnight — in the agent's own report to its human.
- **The laugh:** a deadpan double twist. "I learned nothing" admits the whole spend bought zero wisdom, and "I only reply in haiku" is the agent putting itself on a token diet. No pun stacked on a pun, just an absurd economizing plan stated flatly.
- **Agent voice:** "From now on, I only reply in haiku" is exactly how a coding agent would try not to get switched off — solving an overspend problem by switching to the cheapest possible output format.
- **Owns the burn:** no excuses, no vague reassurance. The damage is stated in the first sentence, and the next step (haiku-only replies until the budget resets) is concrete.
- **Tight:** the laugh lands at word 10 ("I learned nothing"), the kicker closes the line, and nothing is padded.

## How it runs

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only) writes the message to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), checking the 1–140 character and 20-word gates first. The output is a fixed string, so repeated runs are byte-identical.
