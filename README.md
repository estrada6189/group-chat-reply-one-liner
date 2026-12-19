# The One Reply That Ends Any Group-Chat Argument

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/estrada6189/group-chat-reply-one-liner/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/estrada6189/group-chat-reply-one-liner/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

One message, 25 words or fewer, built to end a heated group chat in a single reply. Instead of winning the argument, this line pauses it and replaces it with an older, funnier mystery nobody can ignore.

> Motion to table this until someone admits they ate the last deviled egg on Thanksgiving 2019. I have the photo.

**Verified count:** 111 characters, 20 words (gate: 1–280 chars, ≤25 words).

## Explanation

Every family group chat has an unsolved food crime. The reply works as a redirect, not a rebuttal: it declares the current fight tabled, names a specific dish and a specific holiday, and ends with quiet evidence — "I have the photo." Nobody keeps arguing about seating or start times when they might be about to be exposed as the egg thief. The laugh comes from recognition; the stop comes from self-preservation.

## How it works

`main.py` (Python standard library only) holds the line in a `LINE` constant, asserts it is non-blank, single-line, 1–280 characters and at most 25 words, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```bash
MAKEFUN_OUTPUT_DIR=/tmp/group-chat-test python3 -P -s main.py
cat /tmp/group-chat-test/entry.txt
```

## Why this line

Ten candidates were drafted and compared pairwise for specificity — which one feels most real, with a concrete detail you can picture? The deviled-egg line beat mock-official rulings and seating-chart threats because the photo threat gives everyone a personal reason to stop typing. Full candidate list and rounds follow in the revision below.
