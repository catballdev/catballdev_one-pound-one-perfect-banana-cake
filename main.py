"""Entry script for the "One Pound, One Perfect Banana Cake" competition.

Reads the single-line entry from ``line.txt`` beside this script and writes
its exact bytes deterministically to ``entry.txt`` in ``MAKEFUN_OUTPUT_DIR``
(defaulting to ``/output``) with world-readable ``0644`` permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target output directory, defaulting to ``/output``."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` to ``entry.txt`` inside the resolved output directory."""
    # Anchor the lookup to __file__ so execution from any cwd locates line.txt.
    source_path = Path(__file__).resolve().parent / "line.txt"
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    target_path = out_dir / "entry.txt"
    target_path.write_bytes(source_path.read_bytes())
    # Grant world-read permission so external grading runners can read the file.
    os.chmod(target_path, 0o644)


if __name__ == "__main__":
    main()
