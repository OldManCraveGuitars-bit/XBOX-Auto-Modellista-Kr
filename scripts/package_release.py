"""Package an already built, verified v0.971 EXE and its documentation."""
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VERSION = '0.971'
NAME = f'XBOX-Auto-Modellista-Kr-Patcher-v{VERSION}'

def sha256(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def main():
    exe = ROOT / 'dist' / (NAME + '.exe')
    validation = json.loads((ROOT / 'docs' / 'validation.json').read_text('utf-8'))
    if not validation['success'] or sha256(exe) != validation['exe_sha256']:
        raise SystemExit('EXE must match the full ISO roundtrip validation report.')
    files = [exe, ROOT / 'INSTRUCTIONS-KO.txt', ROOT / 'LICENSE', ROOT / 'README.md']
    files += sorted(p for folder in ['licenses', 'docs'] for p in (ROOT / folder).rglob('*') if p.is_file())
    archive = ROOT / 'dist' / (NAME + '.zip')
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as bundle:
        for path in files:
            name = path.name if path == exe else path.relative_to(ROOT).as_posix()
            entry = zipfile.ZipInfo(name, date_time=(2026, 11, 30, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            bundle.writestr(entry, path.read_bytes())
    with zipfile.ZipFile(archive) as bundle:
        assert bundle.testzip() is None
        assert hashlib.sha256(bundle.read(exe.name)).hexdigest() == validation['exe_sha256']
    sums = ''.join(f'{sha256(p)}  {p.name}\n' for p in [exe, archive])
    (ROOT / 'dist' / 'SHA256SUMS.txt').write_text(sums, 'utf-8')
    print(sums, end='')

if __name__ == '__main__':
    main()
