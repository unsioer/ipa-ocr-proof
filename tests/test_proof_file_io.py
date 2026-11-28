import os
import runpy
import tempfile
import threading
import unittest
from pathlib import Path


replace_proof_file = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / 'scripts/proof_file_io.py'))['replace_proof_file']


@unittest.skipUnless(os.name == 'nt', 'Windows file sharing')
class ProofFilePublishTest(unittest.TestCase):
    def test_locked_target_keeps_old_contents_and_retries_until_reader_closes(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / 'corpus.jsonl'
            staged = Path(folder) / 'staged'
            target.write_text('old\n', encoding='utf-8')
            staged.write_text('new\n', encoding='utf-8')
            reader = target.open(encoding='utf-8')
            try:
                with self.assertRaises(PermissionError):
                    replace_proof_file(staged, target, timeout=0)
                self.assertEqual(reader.read(), 'old\n')
                self.assertTrue(staged.is_file())
                release = threading.Timer(0.35, reader.close)
                release.start()
                try:
                    replace_proof_file(staged, target, timeout=4)
                finally:
                    release.join()
            finally:
                reader.close()
            self.assertEqual(target.read_text(encoding='utf-8'), 'new\n')
            self.assertFalse(staged.exists())
