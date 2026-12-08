"""Best Excuse Wins - writes the funniest excuse for missing a deadline.

The entry is built from named parts so each beat of the joke stays
readable, then joined into a single sentence and checked against the
competition gate (1-140 characters) before it is written out.
"""

# The setup: the deadline itself is the victim, not the worker.
SETUP = "The deadline died because"

# Three escalating household-technology disasters, each one sillier.
LAPTOP = "my laptop froze"
WIFI = "my Wi-Fi eloped with the neighbour's router"
CHARGER = "my charger filed for divorce"

MAX_CHARS = 140


def build_line() -> str:
    """Join the setup and the three disasters into one sentence."""
    disasters = ", ".join([LAPTOP, WIFI, CHARGER])
    line = f"{SETUP} {disasters}."
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, gate is 1-{MAX_CHARS}"
    return line


def main() -> None:
    line = build_line()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
