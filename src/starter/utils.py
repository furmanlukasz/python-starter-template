"""Utility functions."""

from pathlib import Path


def read_file(path: str | Path) -> str:
    """Read and return file contents as a string."""
    return Path(path).read_text(encoding="utf-8")


def ensure_dir(path: str | Path) -> Path:
    """Create directory if it doesn't exist, return the Path."""
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p
