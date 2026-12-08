import os; os.environ.setdefault('CONVERTITORE_LANG', 'it')  # i testi attesi sono in italiano
import os
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import subprocess
import sys
import tempfile
import unittest
import uuid
from pathlib import Path
from PyQt6.QtCore import QEventLoop, QTimer
from PyQt6.QtWidgets import QApplication
from single_instance import SingleInstance, files_from_arguments

APP = Path(__file__).resolve().parents[1] / 'app'
SENDER = '''
import sys
sys.path.insert(0, sys.argv[1])
from PyQt6.QtCore import QCoreApplication
from single_instance import SingleInstance, send_to_primary
app = QCoreApplication([])
instance = SingleInstance(sys.argv[2])
if instance.acquire():
    print('primary'); sys.exit(3)
sys.exit(0 if send_to_primary(sys.argv[3:], sys.argv[2]) else 4)
'''


class SingleInstanceTests(unittest.TestCase):
    def setUp(self):
        self.app = QApplication.instance() or QApplication([])

    def test_arguments_keep_only_existing_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / 'foto.png'
            file.write_bytes(b'x')
            result = files_from_arguments([str(file), str(Path(directory) / 'manca.png'), '--flag', '', directory])
            self.assertEqual(result, [str(file.resolve()), str(Path(directory).resolve())])

    def test_second_launch_forwards_files_to_first_window(self):
        name = 'ConvertitoreTest' + uuid.uuid4().hex[:8]
        primary = SingleInstance(name)
        self.assertTrue(primary.acquire())
        received = []
        loop = QEventLoop()
        primary.files_received.connect(lambda files: (received.extend(files), loop.quit()))
        with tempfile.TemporaryDirectory() as directory:
            script = Path(directory) / 'sender.py'
            script.write_text(SENDER)
            files = [str(Path(directory) / 'a b.pdf'), str(Path(directory) / 'è.jpg')]
            process = subprocess.Popen([sys.executable, str(script), str(APP), name, *files])
            timer = QTimer(); timer.setSingleShot(True); timer.timeout.connect(loop.quit); timer.start(15000)
            loop.exec()
            self.assertEqual(process.wait(15), 0)
        primary.release()
        self.assertEqual(received, files)

    def test_window_adds_and_selects_received_files_or_waits_for_queue(self):
        from main import MainWindow
        window = MainWindow()
        with tempfile.TemporaryDirectory() as directory:
            first, second = Path(directory) / 'uno.txt', Path(directory) / 'due.csv'
            first.write_text('ciao'); second.write_text('a,b')
            window.receive_files([str(first)])
            self.assertEqual(window.files, [str(first.resolve())])
            self.assertEqual(window.rows(), [0])
            third, fourth = Path(directory) / 'tre.txt', Path(directory) / 'quattro.txt'
            third.write_text('a'); fourth.write_text('b')
            window.receive_files([str(third), str(fourth)])
            self.assertEqual(window.rows(), [1, 2])
            window.clear_files()
            window.receive_files([str(first)])
            window.worker = object()
            window.receive_files([str(second)])
            self.assertEqual(len(window.files), 1)
            self.assertEqual(window.pending_files, [str(second)])
            window.worker = None
        window.close()

    def test_lock_is_free_again_after_release(self):
        name = 'ConvertitoreTest' + uuid.uuid4().hex[:8]
        first = SingleInstance(name)
        self.assertTrue(first.acquire())
        first.release()
        second = SingleInstance(name)
        self.assertTrue(second.acquire())
        second.release()


if __name__ == '__main__':
    unittest.main()
