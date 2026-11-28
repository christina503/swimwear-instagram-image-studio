import tempfile
import sys
import unittest
from pathlib import Path

from PIL import Image, ImageChops, ImageStat

sys.path.insert(0, str(Path(__file__).resolve().parent))

from export_post import export, quote_overlay


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "source.png"
        Image.new("RGB", (400, 500), (20, 110, 125)).save(self.source)

    def test_dimensions_profile_and_upscale_disclosure(self):
        result = export(self.source, self.root, "test")
        self.assertTrue(result["upscaled"])
        self.assertEqual(result["visual_qa"], "pending")
        for name, size in [("test-master.png", (3072, 3840)),
                           ("test-instagram.jpg", (1080, 1350))]:
            with Image.open(self.root / name) as image:
                self.assertEqual(image.size, size)
                self.assertEqual(image.mode, "RGB")
                self.assertTrue(image.info.get("icc_profile"))

    def test_no_overwrite(self):
        marker = self.root / "test-master.png"
        marker.write_bytes(b"existing")
        with self.assertRaises(FileExistsError):
            export(self.source, self.root, "test")
        self.assertEqual(marker.read_bytes(), b"existing")

    def test_ratio_change_requires_opt_in(self):
        Image.new("RGB", (500, 300)).save(self.source)
        with self.assertRaisesRegex(ValueError, "Aspect mismatch"):
            export(self.source, self.root, "test")
        self.assertFalse((self.root / "test-master.png").exists())
        result = export(self.source, self.root, "crop", allow_crop=True)
        self.assertEqual(result["effective_source_size"], (240, 300))

    def test_square_and_alpha_flattening(self):
        Image.new("RGBA", (200, 200), (0, 0, 0, 0)).save(self.source)
        export(self.source, self.root, "square", square=True)
        with Image.open(self.root / "square-master.png") as image:
            self.assertEqual(image.size, (3840, 3840))
            self.assertEqual(image.getpixel((50, 50)), (255, 255, 255))

    def test_exif_orientation_applied(self):
        image = Image.new("RGB", (500, 400), "blue")
        exif = image.getexif()
        exif[274] = 6
        image.save(self.source, exif=exif)
        result = export(self.source, self.root, "rotated")
        self.assertEqual(result["oriented_size"], (400, 500))

    def test_quote_has_pixels_inside_safe_region(self):
        font = Path("C:/Windows/Fonts/segoepr.ttf")
        if not font.exists():
            self.skipTest("Windows example font unavailable")
        image = Image.new("RGB", (800, 1000), (20, 110, 125))
        before = image.copy()
        quote_overlay(image, "Make room for a slower tide.", font)
        change = ImageChops.difference(image, before)
        box = change.getbbox()
        self.assertIsNotNone(box)
        self.assertGreater(box[0], 64)
        self.assertLess(box[2], 736)
        self.assertGreater(box[1], 80)
        self.assertLess(box[3], 920)
        self.assertGreater(sum(ImageStat.Stat(change).sum), 0)

    def test_invalid_quote_and_filename(self):
        with self.assertRaises(ValueError):
            export(self.source, self.root, "../escape")
        with self.assertRaises(ValueError):
            export(self.source, self.root, "test", quote="Hello")


if __name__ == "__main__":
    unittest.main()
