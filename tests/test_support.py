import os; os.environ.setdefault('CONVERTITORE_LANG', 'it')  # i testi attesi sono in italiano
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from PyQt6.QtWidgets import QApplication


class SupportButtonTests(unittest.TestCase):
    def setUp(self):
        self.app = QApplication.instance() or QApplication([])

    def window_with(self, url):
        from main import MainWindow
        directory = tempfile.TemporaryDirectory(); self.addCleanup(directory.cleanup)
        (Path(directory.name) / 'release').mkdir()
        (Path(directory.name) / 'release/support.json').write_text(json.dumps({'donation_url': url}))
        with patch('support.distribution_root', return_value=Path(directory.name)):
            window = MainWindow()
            self.addCleanup(window.close)
            return window

    def test_sidebar_button_only_with_a_valid_link(self):
        self.assertTrue(self.window_with('').donate_btn.isHidden())
        self.assertTrue(self.window_with('http://non-sicuro.example').donate_btn.isHidden())
        self.assertFalse(self.window_with('https://ko-fi.com/esempio').donate_btn.isHidden())

    def test_button_opens_the_link(self):
        window = self.window_with('https://ko-fi.com/esempio')
        with patch('support.donation_url', return_value='https://ko-fi.com/esempio'), \
             patch('main.QDesktopServices.openUrl', return_value=True) as opened:
            window.donate_btn.click()
        self.assertEqual(opened.call_args.args[0].toString(), 'https://ko-fi.com/esempio')


if __name__ == '__main__':
    unittest.main()
