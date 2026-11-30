from pathlib import Path
root = Path(SPECPATH)
a = Analysis([str(root / 'src/patcher.py')], pathex=[str(root / 'src')], binaries=[],
    datas=[(str(root / 'patch-data'), 'patch-data'), (str(root / 'licenses'), 'licenses')],
    hiddenimports=[], hookspath=[], hooksconfig={}, runtime_hooks=[], excludes=[], noarchive=False, optimize=0)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, a.binaries, a.datas, [], name='XBOX-Auto-Modellista-Kr-Patcher-v0.971',
    debug=False, bootloader_ignore_signals=False, strip=False, upx=False, console=False,
    disable_windowed_traceback=False, runtime_tmpdir=None, icon='NONE', version=str(root / 'version-info.txt'))
