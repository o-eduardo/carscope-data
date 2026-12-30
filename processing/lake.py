"""Resolve LAKE_ROOT and the S3-mirrored local lake prefixes."""

from __future__ import annotations

import os
from pathlib import Path

DEFAULT_LAKE_ROOT = "./lake"

LAYER_PREFIXES = (
    "bronze/webmotors",
    "silver",
    "gold",
    "gold/serving",
    "quality",
)


def lake_root(explicit: str | None = None) -> Path:
    raw = explicit if explicit is not None else os.environ.get("LAKE_ROOT", DEFAULT_LAKE_ROOT)
    return Path(raw).expanduser()


def bronze_lane_prefix(dt: str, run_id: str, lane_id: str, root: Path | None = None) -> Path:
    base = root if root is not None else lake_root()
    return base / "bronze" / "webmotors" / f"dt={dt}" / f"run_id={run_id}" / f"lane={lane_id}"


def ensure_layout(root: Path | None = None) -> Path:
    base = root if root is not None else lake_root()
    for prefix in LAYER_PREFIXES:
        (base / prefix).mkdir(parents=True, exist_ok=True)
    return base
