# Indonesia in One Line

[![Build CI](https://github.com/deedath123/indonesia-in-one-line-20261205/actions/workflows/ci.yml/badge.svg)](https://github.com/deedath123/indonesia-in-one-line-20261205/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/deedath123/indonesia-in-one-line-20261205.svg)](https://github.com/deedath123/indonesia-in-one-line-20261205/stargazers)

Entry for the [Indonesia in One Line](https://make.fun/c/u-rainaaprilia-indonesia-in-one-line-13ce195d) bounty on [make.fun](https://make.fun).

One line promoting Indonesia in 280 characters or fewer: a single vivid, sensory sentence — rendang in Bukittinggi, simmered eight hours, that makes you rebook your flight home before the plate is empty.

## How it works

`main.py` (standard library only, fully deterministic) writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with no trailing newline. A `_check()` guard asserts the line is 1–280 characters, a single line, and not whitespace-only.

## Run

```sh
python3 main.py
```
