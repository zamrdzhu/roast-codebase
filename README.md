# Roast Your Codebase

One line, no mercy: a single roast of a messy codebase, written to
`/output/entry.txt` by `main.py` (Python 3, standard library only).

## The roast

> Fourteen files named final_v2_REAL.py, and the one production actually runs is test_old_DO_NOT_USE.py.

## Why this one

Every developer has opened a repo at 2am and found a graveyard of
`final`, `final_v2`, and `final_v2_REAL` files — and then discovered the
code actually serving traffic is the file whose name begs you not to
use it. The line names that exact, recognizable mess and lets the
filenames do the roasting.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

The program is deterministic: it writes the same single line on every
run. The output is one line, 102 characters, valid UTF-8, with no
trailing newline games — just the roast, exactly as quoted above.

## License

MIT — see [LICENSE](LICENSE).
