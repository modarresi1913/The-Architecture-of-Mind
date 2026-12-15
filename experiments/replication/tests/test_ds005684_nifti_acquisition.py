"""Unit tests for ds005684 acquisition safety-critical helpers."""
import gzip
import importlib.util
import pathlib
import struct
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).parents[1] / "ds005684_nifti_acquisition.py"
SPEC = importlib.util.spec_from_file_location("ds005684_acquisition", SCRIPT)
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class AnnexKeyTests(unittest.TestCase):
    def test_parses_sha256e_key(self):
        digest = "a" * 64
        self.assertEqual(MOD.parse_annex_key(f"SHA256E-s123--{digest}.nii.gz"), (123, digest))

    def test_rejects_non_sha256e_key(self):
        self.assertEqual(MOD.parse_annex_key("URL-s123--" + "a" * 64), (None, None))

    def test_rejects_malformed_key(self):
        self.assertEqual(MOD.parse_annex_key("SHA256E-sbad--not-a-hash.nii.gz"), (None, None))


class NiftiHeaderTests(unittest.TestCase):
    def make_header(self, endian="<", time_unit=8):
        h = bytearray(348)
        struct.pack_into(endian + "i", h, 0, 348)
        struct.pack_into(endian + "8h", h, 40, 4, 70, 70, 45, 862, 1, 1, 1)
        struct.pack_into(endian + "h", h, 70, 16)
        struct.pack_into(endian + "8f", h, 76, 1, 1, 1, 1, 1.0, 1, 1, 1)
        h[123] = time_unit
        h[344:348] = b"n+1\0"
        return bytes(h)

    def test_little_endian_and_seconds(self):
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "x.nii.gz"
            with gzip.open(p, "wb") as f: f.write(self.make_header("<", 8))
            result = MOD.verify_nifti_header(p)
            self.assertTrue(result["nifti_readable"])
            self.assertEqual(result["endianness"], "little")
            self.assertTrue(result["shape_matches_expected"])
            self.assertEqual(result["tr_seconds"], 1.0)

    def test_big_endian_and_milliseconds(self):
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "x.nii.gz"
            with gzip.open(p, "wb") as f: f.write(self.make_header(">", 16))
            result = MOD.verify_nifti_header(p)
            self.assertTrue(result["nifti_readable"])
            self.assertEqual(result["endianness"], "big")
            self.assertEqual(result["tr_seconds"], 0.001)

    def test_invalid_header_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "x.nii.gz"
            with gzip.open(p, "wb") as f: f.write(b"bad")
            self.assertFalse(MOD.verify_nifti_header(p)["nifti_readable"])


class GzipTests(unittest.TestCase):
    def test_valid_gzip(self):
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "x.gz"
            with gzip.open(p, "wb") as f: f.write(b"payload")
            self.assertTrue(MOD.verify_gzip(p)["gzip_valid"])


if __name__ == "__main__":
    unittest.main()
