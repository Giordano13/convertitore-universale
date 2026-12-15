import os; os.environ.setdefault('CONVERTITORE_LANG', 'it')  # i testi attesi sono in italiano
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from PyQt6.QtWidgets import QApplication


class GuiV23Tests(unittest.TestCase):
    def setUp(self):
        self.app = QApplication.instance() or QApplication([])
        from main import MainWindow
        self.window = MainWindow(); self.addCleanup(self.window.close)
        self.addCleanup(self.window.settings.remove, 'save_beside')

    def test_save_beside_original_skips_folder_dialog(self):
        with tempfile.TemporaryDirectory() as directory:
            first = Path(directory) / 'a' / 'uno.csv'; second = Path(directory) / 'b' / 'due.csv'
            for path in (first, second):
                path.parent.mkdir(); path.write_text('x,y\n1,2\n')
            self.window.add_files([str(first), str(second)]); self.window.table.selectAll()
            self.window.beside_check.setChecked(True)
            with patch('main.QFileDialog.getExistingDirectory') as dialog, patch.object(self.window, 'launch_jobs') as launch:
                self.window.start_conversion()
            dialog.assert_not_called()
            jobs, folder = launch.call_args.args
            self.assertEqual([Path(j['folder']) for j in jobs], [first.parent.resolve(), second.parent.resolve()])
            self.assertEqual(Path(folder), first.parent.resolve())
            self.assertTrue(self.window.settings.value('save_beside', type=bool))

    def test_default_still_asks_for_folder(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'uno.csv'; path.write_text('x\n1\n')
            self.window.add_files([str(path)]); self.window.table.selectAll()
            self.window.beside_check.setChecked(False)
            with patch('main.QFileDialog.getExistingDirectory', return_value='') as dialog:
                self.window.start_conversion()
            dialog.assert_called_once()

    def test_finish_notification_does_not_fail_without_tray(self):
        self.window.total_jobs, self.window.successes, self.window.errors = 3, 2, 1
        self.window.notify_finished(False)
        self.window.notify_finished(True)

    def test_new_controls_follow_the_format(self):
        with tempfile.TemporaryDirectory() as directory:
            from PIL import Image
            photo = Path(directory) / 'foto.png'; Image.new('RGB', (10, 10)).save(photo)
            self.window.add_files([str(photo)]); self.window.table.selectAll()
            self.window.format_combo.setCurrentIndex(self.window.format_combo.findData('jpg'))
            self.assertFalse(self.window.target_kb.isHidden())
            self.window.format_combo.setCurrentIndex(self.window.format_combo.findData('png'))
            self.assertTrue(self.window.target_kb.isHidden())
            self.window.target_kb.setValue(300)
            self.assertEqual(self.window.collect_options()['target_kb'], 300)


if __name__ == '__main__':
    unittest.main()
