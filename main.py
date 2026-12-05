"""Indonesia in One Line — make.fun bounty entry.

Writes one line (1-280 chars) promoting Indonesia to /output/entry.txt.
Deterministic; standard library only.

Verified 2026-12-05: entry is 226 chars / 226 bytes, a single line with no
trailing newline; three runs (two different MAKEFUN_OUTPUT_DIR values plus
one clean env -i run) produced byte-identical entry.txt files, sha256
242e8a60aa07d10a242326d9939e87fe662b5e7797a8dd09cb840b738bfd2267.
"""

import os

LINE = (
    "The rendang in Bukittinggi has simmered eight hours in coconut milk "
    "and chilli, and one spoonful will make you rebook your flight home "
    "before the plate is empty. Indonesia doesn't ask you to visit; "
    "it feeds you until you stay."
)


def _check(line: str) -> None:
    assert isinstance(line, str)
    assert 1 <= len(line) <= 280, f"line length {len(line)} out of range"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert line.strip(), "line must not be whitespace-only"


def main() -> None:
    _check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
