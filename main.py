"""Write the houseplant's one-sentence excuse to entry.txt."""

import os
from pathlib import Path

# Final line, chosen by scorecard against the judge brief: the owner
# waters a plastic fern and wishes it luck, so the real plant's death
# reads as a petty household ranking it finally understood.
EXCUSE = (
    "You watered the plastic fern, wished it luck, and left me next to "
    "it to learn exactly where I ranked in this household."
)


def output_path() -> Path:
    """Return where the harness expects the entry text."""
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")
    path.chmod(0o644)


if __name__ == "__main__":
    main()
