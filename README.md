# Roomba Late Excuse

[![make.fun bounty](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![make.fun rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/xieerbtanm-ship-it/roomba-late-excuse/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![make.fun reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/xieerbtanm-ship-it/roomba-late-excuse/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

Entry for make.fun's "The Funniest One-Line Late Excuse" bounty: the funniest single-sentence excuse for being late, in at most 160 characters.

## The entry

> Sorry I'm late — my Roomba trapped me in the bathroom, and I had to negotiate with a very determined disk.

## How to run

```bash
python3 main.py
```

The program validates the line (UTF-8, 1–160 characters, single line, no leading/trailing whitespace), writes it exactly — with no trailing newline — to `/output/entry.txt` (falling back to `./output/entry.txt` if `/output` is not writable), then reads it back and verifies an exact byte-for-byte match.

Python 3, standard library only. No dependencies.
