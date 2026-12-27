"""One-line excuse program: writes the coffee machine's Monday excuse.

The line, in the machine's own voice (beans, clocking in, unground):
"Monday showed up before my beans clocked in, and I refuse to face it unground."
It is 78 characters, inside the 160-character gate, and deterministic:
every run writes exactly the same bytes.
"""

import os

LINE = "Monday showed up before my beans clocked in, and I refuse to face it unground."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
