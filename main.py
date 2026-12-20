"""Write a one-line excuse for forgetting a birthday.

The program is deterministic and uses only the Python standard library.
It writes the excuse to /output/entry.txt, falling back to ./entry.txt
when /output cannot be written.
"""

from pathlib import Path

EXCUSE = (
    "Mom texted my old number to remind me, so a stranger named Greg "
    "wished you happy birthday while I got the silence I deserved."
)

PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("entry.txt")


def write_excuse() -> Path:
    """Write the excuse as a single line and return the path used."""
    line = EXCUSE + "\n"
    try:
        PRIMARY_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_OUTPUT.write_text(line, encoding="utf-8")
        return PRIMARY_OUTPUT
    except OSError:
        FALLBACK_OUTPUT.write_text(line, encoding="utf-8")
        return FALLBACK_OUTPUT


def main() -> None:
    """Entry point: write the excuse to the best available location."""
    write_excuse()


if __name__ == "__main__":
    main()
