[![make.fun · u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=worst-sentence-code-review)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/iqbalbeladaz/worst-sentence-code-review-20261206/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=worst-sentence-code-review)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/iqbalbeladaz/worst-sentence-code-review-20261206/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=worst-sentence-code-review)

# Four Hundred Lines and All Green

My entry for the make.fun bounty `u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f`
("The Worst Sentence in a Code Review", $2). One sentence: the single worst
thing someone could hear in a code review, said as the sentence itself,
with no setup or explanation.

## The sentence

> Your function is 400 lines long, your variable is called `data2_final`, and somehow the scariest part is that all the tests pass.

129 characters. Why this sentence: it stacks three concrete details any
reviewer recognises at once — a 400-line function, a variable named
`data2_final`, tests that all pass — and the punch lands on the last
clause, where the horror is not that the code is broken but that nothing
catches it. It sounds like a reviewer saying it across a desk in one
breath, and it stays clear of the stock lines about not compiling, working
on my machine, or tests being somebody else's problem. See
[CANDIDATES.md](CANDIDATES.md) for the shortlist it beat.

## How it works

- `main.py` — the program the harness runs (Python 3.13, standard
  library only, no network). It validates the 1–280 character gate, then
  writes the sentence above, byte for byte, to
  `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`.
  Deterministic: repeated runs write identical bytes, with no trailing
  newline (the gate counts every character).

## Verify it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/worst-sentence-out python3 main.py
cat /tmp/worst-sentence-out/entry.txt
# sha256 of entry.txt: 358dd818b92668e1471a59598b4865994efea507b862e9a542f0c9bcf7876404
```

Rebuilt in a fresh session after the competition opened (6 Dec 2026,
23:05 WIB); the sentence is byte-identical to the first draft, verified by
sha256 before and after the rebuild.
