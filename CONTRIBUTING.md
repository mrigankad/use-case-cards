# Contributing

## Adding an industry
Add the name to `INDUSTRIES` in `scripts/check_cards.py` and to the list in `references/card-template.md`. Use a plain sector name, not a client type.

## Adding a deny-list rule
If a new kind of identifier leaks, add a regex next to `LEGAL` or `DOMAIN` in `scripts/check_cards.py`, add a bad example to `scripts/examples/cards.bad.json`, and note the rule in `references/descriptor-guide.md`.

## Testing the checker
```sh
python -I scripts/check_cards.py scripts/examples/cards.sample.csv --deny scripts/examples/deny-list.txt
python -I scripts/check_cards.py scripts/examples/cards.bad.json --deny scripts/examples/deny-list.txt
```
The sample must score 100/100. The bad file must keep failing.

## Style
Plain words, no em or en dashes, no monospace display faces in examples. Every client name in examples is fictional. Never add a real client name to the examples folder.
