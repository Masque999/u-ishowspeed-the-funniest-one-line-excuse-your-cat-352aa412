# The Funniest One-Line Excuse Your Cat Gave for Knocking It Over

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)

A tiny deterministic Python program for the make.fun bounty
"The Funniest One-Line Excuse Your Cat Gave for Knocking It Over".

Running `main.py` writes one funny line — a cat's courtroom-style
excuse for knocking something over, in the cat's own voice — to
`entry.txt` inside `MAKEFUN_OUTPUT_DIR` (or `/output` by default).
The line is validated before writing: one line only, no links,
1 to 280 characters, UTF-8.

## Run

```sh
python3 -P -s main.py
```

No dependencies beyond the Python standard library.
