"""Offline tests for the exact Hammer round trip, edit guards and source layout."""
import contextlib
import gzip
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build
import map_source as maps


class SourceTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        for side in ("content", "game"):
            (self.base / side / "csgo_addons").mkdir(parents=True)
        guard = patch.object(build, "SCRATCH", self.base / "state")
        guard.start()
        self.addCleanup(guard.stop)

    def test_map_roundtrip_is_lossless(self):
        out = self.base / maps.MAP_FILE.name
        maps.unpack(out)
        self.assertEqual(maps.digest(out), maps.expected_hash())
        maps.unpack(out)
        self.assertGreater(out.stat().st_size, 0)

    def test_already_edited_map_survives(self):
        out = self.base / maps.MAP_FILE.name
        out.write_bytes(b"my edits")
        with self.assertRaises(FileExistsError):
            maps.unpack(out)
        self.assertEqual(out.read_bytes(), b"my edits")

    def test_integrity_check_rejects_changed_bytes(self):
        gz = self.base / "invalid.vmap.gz"
        with gzip.open(gz, "wb") as out:
            out.write(b"<!-- dmx encoding keyvalues2 4 format vmap 40 -->\nmodified\n")
        with self.assertRaises(ValueError):
            maps.verify(gz)

    def test_repack_new_edit_updates_hash(self):
        gz = self.base / "edited.vmap.gz"
        sums = self.base / "edited.vmap.sha256"
        data = b"<!-- dmx encoding keyvalues2 4 format vmap 40 -->\neditor changes\n"
        edited = self.base / "edited.vmap"
        edited.write_bytes(data)
        with patch.object(maps, "ARCHIVE", gz), patch.object(maps, "CHECKSUM", sums):
            maps.pack(edited)
            self.assertEqual(maps.verify(gz)[0], maps.digest(edited))
            self.assertEqual(gzip.decompress(gz.read_bytes()), data)

    def test_stage_preserves_hammer_work(self):
        src, dst = build.stage(self.base, "ridge_test", False)
        self.assertEqual(maps.digest(src / "maps" / maps.MAP_FILE.name), maps.expected_hash())
        self.assertTrue((dst / "addoninfo.txt").is_file())
        with self.assertRaises(FileExistsError):
            build.stage(self.base, "ridge_test", False)
        build.stage(self.base, "ridge_test", True)
        user_file = src / "maps/scripts/ridge_walk.js"
        user_file.write_bytes(b"my changes")
        with self.assertRaises(ValueError):
            build.stage(self.base, "ridge_test", True)
        self.assertEqual(user_file.read_bytes(), b"my changes")

    def test_addon_name_cannot_escape(self):
        for name in ("../elsewhere", "game/path", "a.b", "", "A B"):
            with self.assertRaises(ValueError):
                build.stage(self.base, name, False)

    def test_source_contains_only_local_inputs(self):
        inputs = list(build.source_files())
        assets = {rel.as_posix() for side, rel, source in inputs if side == "content"}
        for key in ("maps/scripts/ridge_walk.js", "maps/scripts/ridge_lift.js",
                    "panorama/layout/custom_game/ridge_echo.xml",
                    "panorama/styles/custom_game/ridge_echo.css", "materials/ridge07/canopy.exr"):
            self.assertIn(key, assets)
        for side, rel, src in inputs:
            if side == "game":
                self.assertEqual(rel.suffix, ".txt")
            self.assertTrue(src.is_file() and src.stat().st_size > 0)


if __name__ == "__main__":
    with contextlib.redirect_stdout(io.StringIO()):
        unittest.main(verbosity=2)
