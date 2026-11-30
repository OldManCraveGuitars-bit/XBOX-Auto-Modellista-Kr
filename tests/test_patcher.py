"""Real small-file roundtrip and failure cases for protecting user files."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import patcher

class PatcherTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='automodellista-test-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / '한글 경로 ü'
        self.root.mkdir()
        self.payload = self.root / 'payload'
        self.payload.mkdir()
        for name in ['xdelta3.exe', 'vcruntime140.dll']:
            shutil.copy2(ROOT / 'patch-data' / name, self.payload / name)
        self.source = self.root / '원본 파일.iso'
        self.target = self.root / '기준 한글.iso'
        self.output = self.root / '새 한글 파일.iso'
        self.source.write_bytes(bytes(range(256)) * 400)
        self.target.write_bytes(self.source.read_bytes()[:40000] + '한글 패치 시험'.encode() * 300 + self.source.read_bytes()[42000:])
        result = subprocess.run([str(self.payload / 'xdelta3.exe'), '-e', '-s', str(self.source),
            str(self.target), str(self.payload / 'translation.xdelta')], capture_output=True,
            creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        self.assertEqual(result.returncode, 0, result.stderr)
        def entry(p):
            return dict(size=p.stat().st_size, sha256=patcher.digest(p))
        self.manifest = dict(format=1, version='0.971', game='Auto Modellista (Xbox)',
            source=entry(self.source), target=entry(self.target),
            patch=dict(path='translation.xdelta', **entry(self.payload / 'translation.xdelta')),
            decoder=dict(path='xdelta3.exe', **entry(self.payload / 'xdelta3.exe')),
            runtime=dict(path='vcruntime140.dll', **entry(self.payload / 'vcruntime140.dll')))
        self.save()
        self.original = self.source.read_bytes()
    def save(self):
        (self.payload / 'manifest.json').write_text(json.dumps(self.manifest), 'utf-8')
    def apply(self):
        return patcher.patch(self.source, self.output, root=self.payload)
    def assert_source_intact(self):
        self.assertEqual(self.source.read_bytes(), self.original)
    def test_roundtrip_with_unicode_paths(self):
        result = self.apply()
        self.assertTrue(result['success'])
        self.assertEqual(self.output.read_bytes(), self.target.read_bytes())
        self.assert_source_intact()
    def test_refuses_source_overwrite(self):
        with self.assertRaises(patcher.PatchError):
            patcher.patch(self.source, self.source, root=self.payload)
        self.assert_source_intact()
    def test_refuses_existing_output(self):
        self.output.write_bytes(b'keep existing file')
        with self.assertRaises(patcher.PatchError):
            self.apply()
        self.assertEqual(self.output.read_bytes(), b'keep existing file')
        self.assert_source_intact()
    def test_rejects_same_size_wrong_source(self):
        self.source.write_bytes(b'X' * len(self.original))
        with self.assertRaisesRegex(patcher.PatchError, 'SHA-256'):
            self.apply()
        self.assertFalse(self.output.exists())
    def test_rejects_damaged_payload(self):
        p = self.payload / 'translation.xdelta'
        data = bytearray(p.read_bytes()); data[-1] ^= 1; p.write_bytes(data)
        with self.assertRaisesRegex(patcher.PatchError, '손상'):
            self.apply()
        self.assertFalse(self.output.exists())
        self.assert_source_intact()
    def test_rejects_incorrect_output_hash(self):
        self.manifest['target']['sha256'] = '0' * 64
        self.save()
        with self.assertRaisesRegex(patcher.PatchError, '완성 XISO의 SHA-256'):
            self.apply()
        self.assertFalse(self.output.exists())
        self.assertFalse(list(self.root.glob('.automodellista-kr-*')))
        self.assert_source_intact()
    def test_decoder_failure_cleans_partial_output(self):
        p = self.payload / 'translation.xdelta'
        p.write_bytes(b'not a valid delta')
        self.manifest['patch'].update(size=p.stat().st_size, sha256=patcher.digest(p))
        self.save()
        with self.assertRaisesRegex(patcher.PatchError, '실패'):
            self.apply()
        self.assertFalse(self.output.exists())
        self.assertFalse(list(self.root.glob('.automodellista-kr-*')))
        self.assert_source_intact()
    def test_rejects_path_traversal(self):
        self.manifest['patch']['path'] = '../translation.xdelta'
        self.save()
        with self.assertRaisesRegex(patcher.PatchError, '경로'):
            self.apply()
        self.assertFalse(self.output.exists())

if __name__ == '__main__':
    unittest.main()
