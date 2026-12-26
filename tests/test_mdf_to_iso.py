import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools import mdf_to_iso

TOOLS = Path(__file__).resolve().parents[1] / "tools"
SYNC = b"\x00\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\x00"


def sector(index, stride, payload=b"\xcd" * 2048):
    header = bytes([0, 2, 0, 1])  # minutes, seconds, frames, mode: byte 15 of the sector is the mode
    return SYNC + header + payload + b"\0" * (stride - 16 - 2048)


class MdfToIsoTests(unittest.TestCase):
    def convert(self, stride, count):
        with tempfile.TemporaryDirectory() as tmp:
            source, target = Path(tmp) / "disc.mdf", Path(tmp) / "out" / "disc.iso"
            source.write_bytes(b"".join(sector(i, stride, bytes([i % 251]) * 2048) for i in range(count)))
            report = mdf_to_iso.convert(source, target)
            data = target.read_bytes()
        return report, data

    def test_both_strides_copy_only_user_data(self):
        for stride in (2448, 2352):
            report, data = self.convert(stride, 5)
            self.assertEqual((report["sectors"], report["sector_bytes"], report["iso_bytes"]), (5, stride, 5 * 2048))
            self.assertEqual(len(data), 5 * 2048)
            self.assertEqual(data[2048:2050], b"\x01\x01")

    def test_rejects_other_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            source, target = Path(tmp) / "x.mdf", Path(tmp) / "x.iso"
            source.write_bytes(b"MZ" + b"\0" * 5000)
            with self.assertRaises(ValueError):
                mdf_to_iso.convert(source, target)
            source.write_bytes(b"\0" * (2448 * 3))
            with self.assertRaises(ValueError):
                mdf_to_iso.convert(source, target)
            result = subprocess.run([sys.executable, str(TOOLS / "mdf_to_iso.py"), str(source), str(target)],
                                    capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 3)
            missing = subprocess.run([sys.executable, str(TOOLS / "mdf_to_iso.py"), str(Path(tmp) / "no.mdf"), str(target)],
                                     capture_output=True, text=True, check=False)
            self.assertEqual(missing.returncode, 2)


if __name__ == "__main__":
    unittest.main()
