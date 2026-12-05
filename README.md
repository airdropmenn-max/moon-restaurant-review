# One-Sentence Moon Restaurant Review

Entry for the make.fun bounty
[u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
($2, @airdrop-menn).

`main.py` writes one sentence — a restaurant review of the Moon from a
diner who has just eaten there — to `/output/entry.txt`. It is fully
deterministic: the sentence is a literal string, with no network, clock,
randomness, or input. A self-check in `main.py` enforces the gate:
exactly one sentence, 1–240 characters, not whitespace only.

Final sentence (221 characters):

> Two stars: the waiter apologised that my soup had floated off to the
> next table, then charged me for its flight, but in one-sixth gravity
> even the bill feels light, and the Earthrise through the window is
> worth the chase.

Run with `python3 main.py`; the output is byte-identical on every run.

## License

MIT — see `LICENSE`.
