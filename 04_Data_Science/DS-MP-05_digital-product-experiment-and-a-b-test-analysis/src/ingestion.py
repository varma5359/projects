import csv
import hashlib
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


def digest(path: Path) -> str:
    """Identify a source by its bytes."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def discover_customer_data_sources(data_dir: Path, config: dict) -> list:
    """Inventory the configured snapshot and record source arrival proxies."""
    files = []
    for name in config["tables"]:
        path = Path(data_dir) / f"{name}.csv"
        files.append(
            dict(
                source=name,
                file=path.name,
                sha256=digest(path),
                arrival=datetime.fromtimestamp(
                    path.stat().st_mtime, timezone.utc
                ).isoformat(),
            )
        )
    return files


def load_source_file(file_path: Path, source_config: dict) -> pd.DataFrame:
    """Reject ragged CSVs and repeated headers before pandas can repair them."""
    sep = source_config.get("separator", ",")
    with open(file_path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, delimiter=sep, strict=True)
        header = next(reader, [])
        if not header or len(set(header)) != len(header):
            raise ValueError(f"{file_path}: empty or repeated header")
        for n, row in enumerate(reader, 2):
            if len(row) != len(header):
                raise ValueError(f"{file_path}: malformed row {n}")
    frame = pd.read_csv(file_path, sep=sep, dtype="string", keep_default_na=False)
    if frame.empty:
        raise ValueError(f"{file_path}: no rows")
    return frame
