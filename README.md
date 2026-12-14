# The Eyes They'd Been Hired to Help

[![make.fun bounty](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/wantakimax6/glasses-hired-to-help/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/wantakimax6/glasses-hired-to-help/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

An entry for the make.fun bounty
[The Funniest One-Line Late Excuse](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb):
one single-sentence excuse for being late, at most 160
characters, that a real person would actually say to a boss,
a friend or a date.

> Sorry I'm late — I lost my glasses and spent twenty minutes searching for them with the eyes they'd been hired to help.

Anyone who wears glasses has lived this small paradox: the
search for the glasses has to be carried out by the very eyes
that need them. The excuse is plainly believable, and the laugh
lands on the final clause.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` (Python 3, standard library only) validates the line
against the bounty gate — 1 to 160 characters, one line, one
sentence, UTF-8, no leading/trailing whitespace or control
characters — writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR`
(or `/output` in the grader's container), then reads the file
back and verifies it byte-for-byte: exactly one LF-terminated
line, no CRLF, no BOM.

## License

MIT — see [LICENSE](LICENSE).
