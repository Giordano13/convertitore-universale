import os; os.environ.setdefault('CONVERTITORE_LANG', 'it')  # i testi attesi sono in italiano
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import random
import tempfile
import unittest
from pathlib import Path
from PIL import Image
from engine import convert, FORMATS, kind


def photo(path, size=(2400, 1800)):
    random.seed(4)
    image = Image.effect_noise(size, 50).convert('RGB')
    image = Image.merge('RGB', [image.getchannel(0), image.rotate(180).getchannel(0), image.transpose(Image.Transpose.FLIP_LEFT_RIGHT).getchannel(0)])
    image.save(path, quality=95)
    return path


class ImageV23Tests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(); self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def test_target_kb_keeps_jpg_under_limit(self):
        source = photo(self.root / 'foto.jpg')
        self.assertGreater(source.stat().st_size, 1024 * 1024)
        for limit in (500, 200, 50):
            with self.subTest(limit=limit):
                result = Path(convert(source, self.root / str(limit), 'jpg', {'target_kb': limit, 'quality': 90}))
                self.assertLessEqual(result.stat().st_size, limit * 1024)
                with Image.open(result) as image: image.verify()

    def test_target_kb_works_for_webp_and_avif(self):
        source = photo(self.root / 'foto.png')
        for fmt in ('webp', 'avif'):
            with self.subTest(fmt=fmt):
                result = Path(convert(source, self.root / fmt, fmt, {'target_kb': 150}))
                self.assertLessEqual(result.stat().st_size, 150 * 1024)

    def test_no_limit_means_normal_quality(self):
        source = photo(self.root / 'foto.jpg', (800, 600))
        result = Path(convert(source, self.root / 'out', 'jpg', {'target_kb': 0, 'quality': 90}))
        self.assertGreater(result.stat().st_size, 50 * 1024)

    def test_avif_and_heic_output_and_avif_input(self):
        self.assertIn('avif', FORMATS['image']); self.assertIn('heic', FORMATS['image'])
        source = self.root / 'logo.png'
        Image.new('RGBA', (120, 80), (200, 30, 30, 128)).save(source)
        avif = Path(convert(source, self.root / 'a', 'avif', {}))
        heic = Path(convert(source, self.root / 'h', 'heic', {}))
        from pillow_heif import register_heif_opener
        register_heif_opener()
        for path in (avif, heic):
            with Image.open(path) as image:
                self.assertEqual(image.size, (120, 80))
        self.assertEqual(kind(avif), 'image')
        back = Path(convert(avif, self.root / 'b', 'png', {}))
        with Image.open(back) as image: self.assertEqual(image.size, (120, 80))

    def test_palette_gif_to_heic(self):
        source = self.root / 'anim.gif'
        Image.new('P', (40, 40), 3).save(source)
        result = Path(convert(source, self.root / 'g', 'heic', {}))
        self.assertGreater(result.stat().st_size, 0)


if __name__ == '__main__':
    unittest.main()
