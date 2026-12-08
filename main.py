"""What Your Smart Toaster Thinks ($2.50, https://make.fun/bounty/u-bryanphan-what-your-smart-toaster-thinks-ffc34760), by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run.
"""

import os
from pathlib import Path

LINE = "He burns the toast, blames me, then eats it anyway — I've been silently judging his breakfast choices since 2019."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
