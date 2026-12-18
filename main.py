"""One reply that ends any group-chat argument, for make.fun.

Writes the entry line to /output/entry.txt when that directory is
available (the make.fun harness), otherwise to ./entry.txt locally.
"""

# The mechanism: a confession with an exact count (11 forks) that
# retracts the accusation mid-argument. Nobody can keep fighting once
# the prosecutor pleads guilty to the cutlery.
ENTRY = "Found all 11 forks in my car. I'm withdrawing my concerns about how everyone was raised."


def output_path():
    """Prefer the harness output dir; fall back to the current directory."""
    from pathlib import Path

    harness = Path("/output")
    if harness.is_dir():
        return harness / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    output_path().write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
