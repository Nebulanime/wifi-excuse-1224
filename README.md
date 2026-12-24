# Paid in Electricity and Dust

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/Nebulanime/wifi-excuse-1224/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/Nebulanime/wifi-excuse-1224/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)

> Your call sounded expensive. I am paid in electricity and dust.

The gag: the router is not broken, it is underpaid. It judges the dropped
call like an unreasonable assignment, then reveals its wages — a trickle
of power and whatever settles on its vents. The owner got exactly the
service the pay deserved.

## Files

- `main.py` — validates the entry against the bounty gate and writes it out.
- `README.md` — this file.
- `LICENSE` — license for this entry.
- `.makefun/owner.json` — make.fun owner wallet.
- `.makefun/freshness.json` — drand anchor dating this repository.

## Usage

```bash
python3 main.py
```

This validates the entry (at most 160 characters, a single line, no
surrounding or double spaces, printable ASCII, ending with a full stop)
and writes it to `/output/entry.txt`.

## Expected output

`/output/entry.txt` contains exactly the following — 63 chars, 11 words,
no trailing newline:

```text
Your call sounded expensive. I am paid in electricity and dust.
```
