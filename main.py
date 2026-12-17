"""Works on My Machine — make.fun entry.

Writes the one-line excuse an AI agent gives when its README says
'works on my machine' and nothing else (at most 280 characters).
"""

import os
import sys

CLAIM = "It works on my machine because my machine has seen things: "
EVIDENCE = [
    "three uncommitted fixes, ",
    "a config from 2019, ",
    "and a folder named final_FINAL_v2 that nobody is allowed to touch.",
]
LINE = CLAIM + "".join(EVIDENCE)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "."


def main() -> None:
    assert 1 <= len(LINE) <= 280
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
