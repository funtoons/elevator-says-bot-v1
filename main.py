"""What the Elevator Would Say — make.fun entry.

Writes a single line (the funniest thing a talking elevator could say,
in the elevator's own voice) to /output/entry.txt.

Deterministic and offline: no randomness, no network, no timestamps,
no paths in the output. Two runs produce byte-identical files.
"""

from pathlib import Path

ENTRY = (
    "The emergency phone rang twice in 40 years. "
    "Both times it was me, checking if anyone was listening."
)


def main() -> None:
    # Gate: entry must be 1-120 characters of non-whitespace text.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
