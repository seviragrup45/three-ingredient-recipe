"""Entry for the make.fun bounty "The 3-Ingredient Home Recipe That Tastes Expensive".

Writes one recipe line (at most 160 characters) to /output/entry.txt.
Deterministic: every run writes the exact same line.
"""

import os

# Exactly three ingredients — Medjool dates, tahini, flaky salt — and one
# trick: jammy-hot fruit dragged through cold tahini, so the temperature
# contrast does the work caramel usually does.
LINE = (
    "Split 6 Medjool dates, warm 8 min at 180°C until jammy, drag each "
    "through cold tahini, crown with flaky salt — salted-caramel truffles, "
    "minus the caramel."
)

# The gate requires 1-160 characters, one line, not only whitespace.
assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE.strip()
# Guard the brief itself: all three ingredients must stay named in the line,
# and the exact trick (temperature contrast) must stay in the line too.
assert all(name in LINE for name in ("dates", "tahini", "flaky salt"))
assert "180°C" in LINE and "cold tahini" in LINE


def main() -> None:
    # /output is the sandbox output dir the harness reads entry.txt from.
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local fallback so the entry can be tested outside the sandbox.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
