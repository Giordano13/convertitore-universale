import os; os.environ.setdefault('CONVERTITORE_LANG', 'it')  # i testi attesi sono in italiano
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from engine import convert


def loudness(path):
    result = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(path), '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'],
                            capture_output=True, text=True)
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', result.stderr)[-1])


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'FFmpeg assente')
class NormalizeTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(); self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def test_quiet_audio_is_brought_to_standard_loudness(self):
        source = self.root / 'quiet.wav'
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'sine=frequency=440:duration=4',
                        '-af', 'volume=-30dB', str(source)], check=True)
        plain = convert(source, self.root / 'a', 'mp3', {})
        normalized = convert(source, self.root / 'b', 'mp3', {'normalize': True, 'speed': 1.25})
        self.assertLess(loudness(plain), -40)
        self.assertAlmostEqual(loudness(normalized), -16, delta=1.5)

    def test_video_audio_can_be_normalized(self):
        source = self.root / 'clip.mp4'
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc=duration=2:size=320x240:rate=10',
                        '-f', 'lavfi', '-i', 'sine=frequency=330:duration=2', '-af', 'volume=-25dB', '-shortest',
                        '-c:v', 'libx264', '-c:a', 'aac', str(source)], check=True)
        result = convert(source, self.root / 'v', 'mkv', {'normalize': True})
        self.assertGreater(loudness(result), -22)


if __name__ == '__main__':
    unittest.main()
