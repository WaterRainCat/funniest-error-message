# IDEA.md — Funniest Error Message for Real Life

## The moment

Clean laundry, folded, carried to the bedroom — and then it lands on the
chair. Three days later it is still there, in a neat-ish pile, and the
chair has quietly become its home. Everyone has lived it: the chair is
not storage, it is a second wardrobe that nobody admits to using.

## The line

> Error 404: Clean Laundry Not Found — the chair has been wearing it for three days and sees no problem.

## Why this line

- **Specific, not generic.** It names a concrete object and a concrete
  number of days — the chair, three days — instead of gesturing at
  "laundry lol". The reader can see the exact pile.
- **The error code feeds the joke.** 404 means "not found", and the
  laundry really is not found — because the chair took it. The code is
  deadpan and realistic, the kind of string a real system would print,
  and the punchline is what explains it.
- **The turn is the punchline.** The first half sounds like a normal
  system error; the second half reframes the chair as the culprit, and
  the final words — "sees no problem" — hand the chair a deadpan
  attitude. The funniest words sit last, earning the read.
- **Lands on the first read.** No wordplay to decode, no reference to
  chase. The chair pile is instantly recognisable the first time you
  read it.
- **Good-natured.** The joke pokes at the situation — everyone's
  laundry chair — not at any person or group. The speaker is the butt
  of it, not anyone else.
- **Tight.** One sentence, 20 words, 102 characters. No filler, no
  setup padding. It lands in one breath, out loud.

## Alternatives considered and rejected

- *"Error 0xSNOOZE: alarm snoozed 9 times, you are now 47 minutes late,
  and the clock would like to remind you it did its job"* — warm and
  relatable, but the invented hex code is gimmicky next to a plain 404,
  and the blame-the-user twist is slower than the chair's deadpan.
- *"Error 503: Umbrella Service Unavailable — it only rains on days
  you leave it at home"* — a clean setup, but the punchline is just the
  premise restated; there is no second turn.
- *"Error 418: Fridge empty, motivation not found — you opened the door
  12 times expecting different results"* — the "expecting different
  results" gag is a well-worn template; the judge will have seen it
  before.

## Implementation

`main.py` writes the line verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`), no trailing newline, and asserts the gate itself
(1–180 characters, at most 25 words, single line) before writing.
Python 3.13 standard library only, deterministic: the same bytes every
run.
