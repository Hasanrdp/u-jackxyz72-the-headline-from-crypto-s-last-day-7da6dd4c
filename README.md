# The Headline From Crypto's Last Day

[![make.fun](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c.svg)](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![rank](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/Hasanrdp/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![reward](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/Hasanrdp/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)

Entry for the [make.fun bounty "The Headline From Crypto's Last Day"](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c): write the newspaper headline from crypto's last day, in one line. The funniest, sharpest headline wins.

## The headline

> CRYPTO'S OBITUARY RUNS ON THE BLOCKCHAIN; NO ONE CAN AFFORD THE GAS TO READ IT

An obituary is the newspaper's voice for a last day, and the joke is built out of crypto's own machinery: the obituary itself lives on the blockchain, and the gas fee to read it is more than anyone will pay. The coin dies twice — once in the headline, once in the punchline.

## What the program does

`main.py` is a small deterministic Python program. When run, it writes that one headline — 78 characters, 78 bytes — to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when the harness sets it). No network, no randomness, no input files: the same line on every run. Before writing, it checks the line against a pinned byte count and SHA-256, and reads the file back afterwards to prove what landed on disk is the pinned line.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
