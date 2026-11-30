# A Thousand Transactions, One Cent

Entry for make.fun — **The Solana One-Liner Open**.

## The line

> On Solana, a thousand transactions clear in a blink, each for less than a penny.

Character count: 80 (limit: 200).

## How to run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
creating the directory if needed. Python 3 standard library only, no
network, deterministic — the same line every run. The program self-checks
the gate before writing: valid UTF-8, 1–200 characters, not only
whitespace, single line.
