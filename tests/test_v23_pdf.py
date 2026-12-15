import os; os.environ.setdefault('CONVERTITORE_LANG', 'it')  # i testi attesi sono in italiano
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from pypdf import PdfReader
from operations import execute


def sample_pdf(path, images=2):
    import pymupdf
    from PIL import Image
    with pymupdf.open() as doc:
        for i in range(images):
            page = doc.new_page()
            picture = Path(path).with_name(f'img{i}.png')
            Image.new('RGB', (200, 100), (40 * i, 120, 200)).save(picture)
            page.insert_image(pymupdf.Rect(50, 50, 250, 150), filename=str(picture))
            page.insert_text((50, 300), f'Pagina {i + 1}')
        doc.save(path)
    return path


class PdfV23Tests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(); self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def test_protect_then_unlock_roundtrip(self):
        source = sample_pdf(self.root / 'doc.pdf')
        locked, opened = self.root / 'locked.pdf', self.root / 'open.pdf'
        execute('protect_pdf', [str(source)], str(locked), 'pdf', {'pdf_password': 'segreta123'})
        reader = PdfReader(locked)
        self.assertTrue(reader.is_encrypted)
        self.assertFalse(reader.decrypt('sbagliata'))
        with self.assertRaises(ValueError):
            execute('unlock_pdf', [str(locked)], str(self.root / 'x.pdf'), 'pdf', {'pdf_password': 'sbagliata'})
        execute('unlock_pdf', [str(locked)], str(opened), 'pdf', {'pdf_password': 'segreta123'})
        reader = PdfReader(opened)
        self.assertFalse(reader.is_encrypted)
        self.assertEqual(len(reader.pages), 2)
        self.assertIn('Pagina 2', reader.pages[1].extract_text())

    def test_password_rules(self):
        source = sample_pdf(self.root / 'doc.pdf')
        for options in ({}, {'pdf_password': 'abc'}):
            with self.subTest(options=options), self.assertRaises(ValueError):
                execute('protect_pdf', [str(source)], str(self.root / 'p.pdf'), 'pdf', options)
        with self.assertRaises(ValueError):
            execute('unlock_pdf', [str(source)], str(self.root / 'u.pdf'), 'pdf', {'pdf_password': 'qualcosa'})

    def test_extract_images_to_zip(self):
        source = sample_pdf(self.root / 'doc.pdf', images=3)
        target = self.root / 'img.zip'
        execute('extract_images', [str(source)], str(target), 'zip', {})
        with zipfile.ZipFile(target) as archive:
            names = archive.namelist()
        self.assertEqual(len(names), 3)
        self.assertTrue(all(name.startswith('pagina_') for name in names))

    def test_pdf_without_images_reports_it(self):
        from reportlab.pdfgen import canvas
        source = self.root / 'text.pdf'; c = canvas.Canvas(str(source)); c.drawString(72, 720, 'Solo testo'); c.save()
        with self.assertRaises(ValueError):
            execute('extract_images', [str(source)], str(self.root / 'none.zip'), 'zip', {})
        self.assertFalse((self.root / 'none.zip').exists())

    def test_history_never_stores_passwords(self):
        from state_store import StateStore
        store = StateStore(str(self.root / 'state'))
        source = sample_pdf(self.root / 'doc.pdf')
        job = dict(operation='protect_pdf', sources=[str(source)], format='pdf', options={'pdf_password': 'segreta123', 'dpi': 150})
        store.add_history(job, False, 'errore')
        text = json.dumps(store.history())
        self.assertNotIn('segreta123', text)
        self.assertEqual(store.history()[0]['job']['options'], {'dpi': 150})
        self.assertEqual(job['options']['pdf_password'], 'segreta123')


if __name__ == '__main__':
    unittest.main()
