import os; os.environ.setdefault('CONVERTITORE_LANG', 'it')  # i testi attesi sono in italiano
import os
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import tempfile
import unittest
from pathlib import Path
from operations import execute, shrink_pdf


def photo_pdf(path, size=2400):
    """PDF with one noisy, high-resolution photo: the typical heavy scan."""
    import pymupdf
    from PIL import Image
    import random
    random.seed(1)
    image = Image.effect_noise((size, size), 60).convert('RGB')
    image = Image.merge('RGB', [image.getchannel(0), image.rotate(90).getchannel(0), image.rotate(180).getchannel(0)])
    picture = Path(path).with_suffix('.png')
    image.save(picture)
    with pymupdf.open() as doc:
        page = doc.new_page(width=595, height=842)
        page.insert_image(page.rect, filename=str(picture))
        page.insert_text((50, 50), 'Testo da conservare')
        doc.save(path)


class ShrinkPdfTests(unittest.TestCase):
    def test_photo_pdf_becomes_smaller_and_keeps_text(self):
        import pymupdf
        with tempfile.TemporaryDirectory() as directory:
            source, target = Path(directory) / 'scan.pdf', Path(directory) / 'out.pdf'
            photo_pdf(source)
            before, after = shrink_pdf(source, target, 'strong')
            self.assertLess(after, before / 2)
            with pymupdf.open(target) as doc:
                self.assertEqual(len(doc), 1)
                self.assertIn('Testo da conservare', doc[0].get_text())

    def test_levels_are_ordered_and_tool_runs_through_execute(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'scan.pdf'
            photo_pdf(source)
            sizes = {}
            for level in ('light', 'medium', 'strong'):
                target = Path(directory) / f'{level}.pdf'
                execute('shrink_pdf', [str(source)], str(target), 'pdf', {'shrink_level': level})
                sizes[level] = target.stat().st_size
            self.assertGreaterEqual(sizes['light'], sizes['medium'])
            self.assertGreaterEqual(sizes['medium'], sizes['strong'])

    def test_already_small_pdf_is_never_made_bigger(self):
        from reportlab.pdfgen import canvas
        with tempfile.TemporaryDirectory() as directory:
            source, target = Path(directory) / 'text.pdf', Path(directory) / 'out.pdf'
            c = canvas.Canvas(str(source)); c.drawString(72, 720, 'Solo testo'); c.save()
            before, after = shrink_pdf(source, target)
            self.assertLessEqual(after, before)
            self.assertLessEqual(target.stat().st_size, source.stat().st_size)


if __name__ == '__main__':
    unittest.main()
