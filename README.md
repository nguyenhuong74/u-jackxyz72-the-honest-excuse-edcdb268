[![make.fun bounty](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/nguyenhuong74/u-jackxyz72-the-honest-excuse-edcdb268/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/nguyenhuong74/u-jackxyz72-the-honest-excuse-edcdb268/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)

# The Honest Excuse

A small, deterministic Python program (standard library only) that writes
one line to `/output/entry.txt`: the excuse you give your boss for missing
a deadline, honest enough that it might actually work.

No traffic. No sick pet. Just the very relatable, very small confession
that the delay came from polishing things that already worked while
avoiding one embarrassing question.

## The entry line

> Sorry it's late: I kept fixing things that already worked because the one part I didn't understand felt too embarrassing to ask about on Tuesday.

The line is 145 characters, on a single line.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program creates `/output` if it does not already exist, then writes
the excuse followed by a single trailing newline. It takes no input and
always produces the same output.

## Validation

Before writing, `validate()` in `main.py` enforces the entry gate and
raises an error instead of writing an invalid file if any check fails:

- the text is 1–280 characters long;
- the text is not only whitespace;
- the text is a single line, with no newline or carriage return;
- the text contains no control characters;
- the text encodes cleanly as UTF-8.
