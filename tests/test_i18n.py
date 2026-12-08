import os; os.environ.setdefault('CONVERTITORE_LANG', 'it')  # questo processo resta in italiano
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import re
import subprocess
import sys
import unittest
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / 'app'
sys.path.insert(0, str(APP))
from translations_en import EN

ENGLISH_WINDOW = r'''
import os, sys, tempfile
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from PyQt6.QtWidgets import QApplication, QTableWidgetItem
from i18n import install
from main import MainWindow
app = QApplication([]); install(app)
w = MainWindow(); w.show(); app.processEvents()
checks = {
    'title': w.windowTitle().startswith('Universal Converter'),
    'add': w.open_btn.text() == 'Add files',
    'convert': w.convert_btn.text() == 'Convert selected',
    'preset': w.preset_combo.currentText() == 'Custom' and w.preset_combo.currentData() == 'Personalizzato',
    'status': w.status.text() == 'Add files to get started.',
}
with tempfile.TemporaryDirectory() as d:
    for name in ('a.png', 'b.csv'):
        p = Path(d) / name; p.write_text('x'); w.add_files([str(p)])
    checks['type'] = w.table.item(0, 1).text() == 'Images'
    checks['waiting'] = w.table.item(0, 3).text() == 'Waiting' and w.status_code(0) == 'In attesa'
    w.table.setItem(1, 3, QTableWidgetItem('Fatto')); w.decorate_status(1)
    checks['done'] = w.table.item(1, 3).text() == 'Done'
    w.status_filter.setCurrentIndex(w.status_filter.findData('done'))
    checks['filter'] = w.table.isRowHidden(0) and not w.table.isRowHidden(1)
    w.status_filter.setCurrentIndex(0)
    w.preset_combo.setCurrentIndex(w.preset_combo.findData('Email e WhatsApp'))
    checks['preset_applied'] = w.quality_spin.value() == 72
    w.table.selectAll(); app.processEvents()
    checks['badge'] = w.selection_badge.text() == '2 files'
bad = [k for k, v in checks.items() if not v]
print('FAIL ' + ','.join(bad) if bad else 'OK')
'''


class TranslationTests(unittest.TestCase):
    def test_patterns_have_matching_placeholders(self):
        for key, value in EN.items():
            holes = len(re.findall(r'\{\}|\{#\}', key))
            if holes:
                self.assertEqual(holes, value.count('{}'), key)

    def test_english_window_is_translated_and_still_works(self):
        env = dict(os.environ, CONVERTITORE_LANG='en', QT_QPA_PLATFORM='offscreen')
        result = subprocess.run([sys.executable, '-c', ENGLISH_WINDOW, str(APP)], capture_output=True, text=True, env=env, timeout=120)
        self.assertIn('OK', result.stdout, result.stdout + result.stderr)

    def test_italian_is_unchanged(self):
        from i18n import tr
        self.assertEqual(tr('Aggiungi file'), 'Aggiungi file')

    def test_dynamic_messages(self):
        import i18n
        previous, i18n._language = i18n._language, 'en'
        try:
            self.assertEqual(i18n.tr('1 file'), '1 file')
            self.assertEqual(i18n.tr('3 file'), '3 files')
            self.assertEqual(i18n.tr('Formato diverso per ogni file'), 'Different format for each file')
            self.assertEqual(i18n.tr('Different format for each file'), 'Different format for each file')
            self.assertEqual(i18n.tr('foto.jpg: Elaborazione immagini'), 'foto.jpg: Processing images')
            self.assertEqual(i18n.tr('Testo sconosciuto'), 'Testo sconosciuto')
        finally:
            i18n._language = previous


if __name__ == '__main__':
    unittest.main()
