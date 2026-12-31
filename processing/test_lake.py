"""Tests for configurable local lake layout."""

from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path

from processing.lake import bronze_lane_prefix, ensure_layout, lake_root


class LakeLayoutTest(unittest.TestCase):
    def test_default_root_is_relative_lake(self) -> None:
        previous = os.environ.pop("LAKE_ROOT", None)
        try:
            self.assertEqual(lake_root(), Path("./lake"))
        finally:
            if previous is not None:
                os.environ["LAKE_ROOT"] = previous

    def test_env_overrides_root(self) -> None:
        previous = os.environ.get("LAKE_ROOT")
        os.environ["LAKE_ROOT"] = "/tmp/carscope-lake-test"
        try:
            self.assertEqual(lake_root(), Path("/tmp/carscope-lake-test"))
        finally:
            if previous is None:
                os.environ.pop("LAKE_ROOT", None)
            else:
                os.environ["LAKE_ROOT"] = previous

    def test_bronze_prefix_mirrors_s3_partitions(self) -> None:
        prefix = bronze_lane_prefix(
            "2026-01-15",
            "00000000-0000-4000-8000-000000000001",
            "DEMO-SP-AUTO",
            root=Path("/lake"),
        )
        self.assertEqual(
            prefix,
            Path(
                "/lake/bronze/webmotors/dt=2026-01-15/"
                "run_id=00000000-0000-4000-8000-000000000001/lane=DEMO-SP-AUTO"
            ),
        )

    def test_ensure_layout_creates_layer_prefixes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = ensure_layout(Path(tmp))
            self.assertTrue((root / "bronze" / "webmotors").is_dir())
            self.assertTrue((root / "silver").is_dir())
            self.assertTrue((root / "gold" / "serving").is_dir())
            self.assertTrue((root / "quality").is_dir())


if __name__ == "__main__":
    unittest.main()
