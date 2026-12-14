"""Duplicate file finder grouped by byte size and SHA-256 digest."""

import hashlib
from collections import defaultdict
from pathlib import Path


def sha256_file(path: Path, chunk_size: int = 65536) -> str:
    """Compute SHA-256 hex digest of a file."""
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        while chunk := fh.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def find_duplicates(root: Path) -> list[list[Path]]:
    """Return groups of files in root with identical contents."""
    by_size: dict[int, list[Path]] = defaultdict(list)
    for path in root.rglob("*"):
        if path.is_file():
            by_size[path.stat().st_size].append(path)

    duplicates: list[list[Path]] = []
    for candidates in by_size.values():
        if len(candidates) < 2:
            continue
        by_hash: dict[str, list[Path]] = defaultdict(list)
        for file_path in candidates:
            by_hash[sha256_file(file_path)].append(file_path)
        for group in by_hash.values():
            if len(group) > 1:
                duplicates.append(sorted(group))
    return sorted(duplicates, key=lambda g: str(g[0]))
