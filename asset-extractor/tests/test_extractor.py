import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extract import extract, safe_name, make_preview
from PIL import Image


class ExtractorTests(unittest.TestCase):
    def test_safe_name(self):
        self.assertEqual(safe_name("../BODY 0032"), "BODY_0032")
        self.assertEqual(safe_name("..."), "unnamed")

    def test_contact_sheet_uses_actual_png(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            Image.new("RGBA", (20, 31), (220, 10, 10, 200)).save(root/"BODY_0032.png")
            make_preview(root, [{"name": "BODY_0032", "file": "BODY_0032.png"}])
            with Image.open(root/"preview.png") as im:
                self.assertGreater(im.width, 0)

    def test_invalid_bundle_is_failure_not_fake_png(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            source = root/"bad.unity3d"
            source.write_bytes(b"Not a Unity bundle")
            dest = root/"out"
            report = extract(source, dest, preview=True)
            self.assertEqual(report["status"], "fail")
            self.assertEqual(report["sprites"], [])
            self.assertTrue((dest/"manifest.json").exists())
            self.assertFalse((dest/"preview.png").exists())


if __name__ == "__main__":
    unittest.main()
