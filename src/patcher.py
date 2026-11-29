"""Offline Windows XISO patcher with source, payload and output SHA-256 checks."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

VERSION = '0.965'
TITLE = '아우토 모델리스타 Xbox 한글 패처'

class PatchError(Exception):
    pass

def resource_root():
    return Path(sys._MEIPASS) if getattr(sys, 'frozen', False) else Path(__file__).resolve().parents[1]

def digest(path, progress=lambda value: None):
    path = Path(path)
    size = path.stat().st_size
    completed = 0
    h = hashlib.sha256()
    with path.open('rb') as f:
        while chunk := f.read(4 * 1024 * 1024):
            h.update(chunk)
            completed += len(chunk)
            progress(completed / max(size, 1))
    return h.hexdigest()

def resource(root, name):
    rel = PurePosixPath(name)
    if rel.is_absolute() or '..' in rel.parts or '\\' in name or ':' in name:
        raise PatchError('내장 패치 파일 경로가 올바르지 않습니다.')
    result = root.joinpath(*rel.parts).resolve()
    if not result.is_relative_to(root.resolve()):
        raise PatchError('내장 패치 파일 경로가 올바르지 않습니다.')
    return result

def load_manifest(root=None):
    root = Path(root) if root is not None else resource_root() / 'patch-data'
    m = json.loads((root / 'manifest.json').read_text('utf-8'))
    if m.get('format') != 1 or m.get('version') != VERSION or m.get('game') != 'Auto Modellista (Xbox)':
        raise PatchError('지원하지 않는 패치 데이터입니다.')
    for item in [m['source'], m['target'], m['patch'], m['decoder'], m['runtime']]:
        if not isinstance(item['size'], int) or item['size'] <= 0 or not re.fullmatch('[a-f0-9]{64}', item['sha256']):
            raise PatchError('내장 파일 검증 정보가 올바르지 않습니다.')
    return root, m

def verify_payload(root=None):
    root, m = load_manifest(root)
    for key in ['patch', 'decoder', 'runtime']:
        item = m[key]
        p = resource(root, item['path'])
        if p.stat().st_size != item['size'] or digest(p) != item['sha256']:
            raise PatchError('내장 패치 데이터가 손상되었습니다: ' + key)
    flags = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
    result = subprocess.run([str(resource(root, m['decoder']['path'])), '-V'],
        stdin=subprocess.DEVNULL, capture_output=True, creationflags=flags, timeout=20)
    if result.returncode:
        raise PatchError('내장 패치 엔진을 실행할 수 없습니다.')
    return root, m

def patch(source, output, *, root=None, log=lambda message: None, progress=lambda value: None):
    source, output = Path(source).resolve(), Path(output).resolve()
    if source == output:
        raise PatchError('원본과 다른 저장 파일 이름을 선택해 주세요.')
    if output.exists():
        raise PatchError('저장할 파일이 이미 있습니다. 새 파일 이름을 선택해 주세요.')
    if not source.is_file():
        raise PatchError('원본 XISO를 찾을 수 없습니다.')
    if not output.parent.is_dir():
        raise PatchError('저장 폴더를 찾을 수 없습니다.')
    root, m = verify_payload(root)
    if source.stat().st_size != m['source']['size']:
        raise PatchError('지원하는 원본 XISO 크기가 아닙니다. README의 대상 원본을 확인해 주세요.')
    if shutil.disk_usage(output.parent).free < m['target']['size'] + 128 * 1024 * 1024:
        raise PatchError('저장 위치에 약 2 GB의 여유 공간이 필요합니다.')
    log('원본 XISO의 SHA-256을 확인하고 있습니다.')
    original_hash = digest(source, lambda p: progress(p * .25))
    if original_hash != m['source']['sha256']:
        raise PatchError('원본 XISO의 SHA-256이 다릅니다. README에 기재된 원본이 필요합니다.')
    flags = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
    with tempfile.TemporaryDirectory(prefix='.automodellista-kr-', dir=output.parent) as folder:
        temporary = Path(folder) / 'patched.iso'
        log('한글 패치를 적용하고 있습니다.')
        arguments = [str(resource(root, m['decoder']['path'])), '-d', '-s', str(source),
            str(resource(root, m['patch']['path'])), str(temporary)]
        process = subprocess.Popen(arguments, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, creationflags=flags)
        deadline = time.monotonic() + 900
        try:
            while True:
                try:
                    _, error = process.communicate(timeout=.2)
                    break
                except subprocess.TimeoutExpired:
                    size = temporary.stat().st_size if temporary.exists() else 0
                    progress(.25 + .5 * min(size / m['target']['size'], 1))
                    if time.monotonic() > deadline:
                        raise PatchError('패치 적용 시간이 초과되었습니다.')
        except BaseException:
            if process.poll() is None:
                process.kill()
            process.communicate()
            raise
        if process.returncode:
            raise PatchError('패치 적용에 실패했습니다.\n' + error.decode('utf-8', errors='replace')[-1200:])
        if not temporary.is_file() or temporary.stat().st_size != m['target']['size']:
            raise PatchError('완성 XISO의 크기가 일치하지 않습니다.')
        log('완성 XISO의 SHA-256을 확인하고 있습니다.')
        target_hash = digest(temporary, lambda p: progress(.75 + .25 * p))
        if target_hash != m['target']['sha256']:
            raise PatchError('완성 XISO의 SHA-256이 일치하지 않아 저장하지 않았습니다.')
        if output.exists():
            raise PatchError('저장할 파일이 이미 있어 덮어쓰지 않았습니다.')
        # Windows rename is atomic and refuses an existing destination.
        if os.name == 'nt':
            temporary.rename(output)
        else:
            os.link(temporary, output)
            temporary.unlink()
    progress(1)
    log('완료: ' + str(output))
    return dict(success=True, version=VERSION, frozen=bool(getattr(sys, 'frozen', False)),
        source_sha256=original_hash, output_sha256=target_hash, output_size=m['target']['size'],
        source_preserved=True, completed_at=datetime.datetime.now(datetime.timezone.utc).isoformat())

def build_window(hidden=False):
    import tkinter as tk
    from tkinter import ttk, filedialog, messagebox, font
    _, manifest = load_manifest()
    window = tk.Tk()
    if hidden:
        window.withdraw()
    window.title(TITLE + ' v' + VERSION)
    window.geometry('840x620')
    window.minsize(800, 580)
    font.nametofont('TkDefaultFont').configure(family='맑은 고딕', size=10)
    font.nametofont('TkTextFont').configure(family='맑은 고딕', size=10)
    style = ttk.Style(window)
    if 'vista' in style.theme_names():
        style.theme_use('vista')
    source, output = tk.StringVar(), tk.StringVar()
    status = tk.StringVar(value='원본 XISO와 저장 위치를 선택해 주세요.')
    events, state = queue.Queue(), {'busy': False}
    outer = ttk.Frame(window, padding=22)
    outer.pack(fill='both', expand=True)
    ttk.Label(outer, text='auto modellista', font=('맑은 고딕', 23, 'bold')).pack(anchor='w')
    ttk.Label(outer, text='Xbox 한글 패처  v' + VERSION, font=('맑은 고딕', 13)).pack(anchor='w', pady=(3, 12))
    ttk.Label(outer, text='원본은 보존하고 별도의 한글 XISO를 만듭니다.', wraplength=750).pack(anchor='w')
    ttk.Label(outer, text='대상 원본: USA·Japan (En,Ja,Fr,De,Es,It) XISO', wraplength=750).pack(anchor='w', pady=(4, 12))
    fields = ttk.Frame(outer)
    fields.pack(fill='x')
    fields.columnconfigure(1, weight=1)
    def choose_source():
        selected = filedialog.askopenfilename(title='원본 XISO 선택', filetypes=[('Xbox XISO', '*.iso'), ('모든 파일', '*.*')])
        if selected:
            source.set(selected)
            if not output.get():
                output.set(str(Path(selected).parent / manifest['target']['filename']))
    def choose_output():
        selected = filedialog.asksaveasfilename(title='새 한글 XISO 저장 위치',
            initialfile=manifest['target']['filename'], defaultextension='.iso',
            filetypes=[('Xbox XISO', '*.iso')], confirmoverwrite=False)
        if selected:
            output.set(selected)
    ttk.Label(fields, text='원본 XISO').grid(row=0, column=0, sticky='w', pady=8)
    original_entry = ttk.Entry(fields, textvariable=source)
    original_entry.grid(row=0, column=1, sticky='ew', padx=12)
    source_button = ttk.Button(fields, text='찾아보기', command=choose_source)
    source_button.grid(row=0, column=2)
    ttk.Label(fields, text='저장할 XISO').grid(row=1, column=0, sticky='w', pady=8)
    output_entry = ttk.Entry(fields, textvariable=output)
    output_entry.grid(row=1, column=1, sticky='ew', padx=12)
    output_button = ttk.Button(fields, text='저장 위치', command=choose_output)
    output_button.grid(row=1, column=2)
    ttk.Label(outer, text='저장 위치에 약 2 GB의 여유 공간이 필요합니다.', wraplength=750).pack(anchor='w', pady=(10, 4))
    ttk.Label(outer, textvariable=status, wraplength=750).pack(anchor='w', pady=(4, 9))
    bar = ttk.Progressbar(outer, maximum=100)
    bar.pack(fill='x')
    logbox = tk.Text(outer, height=9, wrap='word', font=('맑은 고딕', 9), state='disabled')
    logbox.pack(fill='both', expand=True, pady=12)
    def append(message):
        logbox.configure(state='normal')
        logbox.insert('end', message + '\n')
        logbox.see('end')
        logbox.configure(state='disabled')
    controls = [original_entry, output_entry, source_button, output_button]
    def start():
        if state['busy']:
            return
        if not source.get() or not output.get():
            messagebox.showerror('파일 선택', '원본 XISO와 저장 위치를 선택해 주세요.')
            return
        selected = source.get(), output.get()
        state['busy'] = True
        apply_button.configure(state='disabled')
        for widget in controls:
            widget.configure(state='disabled')
        def worker():
            try:
                result = patch(*selected, log=lambda s: events.put(('log', s)),
                    progress=lambda p: events.put(('progress', p)))
                events.put(('done', result))
            except Exception as error:
                events.put(('error', str(error)))
        threading.Thread(target=worker, daemon=True).start()
    footer = ttk.Frame(outer)
    footer.pack(fill='x')
    def hashes():
        messagebox.showinfo('SHA-256', '대상 원본\n' + manifest['source']['sha256'] +
            '\n\n완성 XISO\n' + manifest['target']['sha256'])
    ttk.Button(footer, text='대상 해시 보기', command=hashes).pack(side='left')
    apply_button = ttk.Button(footer, text='한글 패치 적용', command=start)
    apply_button.pack(side='right')
    def poll():
        try:
            while True:
                kind, value = events.get_nowait()
                if kind == 'log':
                    status.set(value)
                    append(value)
                elif kind == 'progress':
                    bar['value'] = value * 100
                else:
                    state['busy'] = False
                    apply_button.configure(state='normal')
                    for widget in controls:
                        widget.configure(state='normal')
                    if kind == 'done':
                        status.set('한글 XISO 생성과 해시 검증이 완료되었습니다.')
                        messagebox.showinfo('완료', '한글 XISO를 만들었습니다.\n\nSHA-256\n' + value['output_sha256'])
                    else:
                        status.set('중단됨: ' + value)
                        append(value)
                        messagebox.showerror('패치 중단', value)
        except queue.Empty:
            pass
        window.after(100, poll)
    def close():
        if state['busy']:
            messagebox.showinfo('패치 진행 중', '파일 검증이 끝날 때까지 기다려 주세요.')
        else:
            window.destroy()
    window.protocol('WM_DELETE_WINDOW', close)
    window.after(100, poll)
    return window

def main():
    parser = argparse.ArgumentParser(description=TITLE)
    parser.add_argument('--self-test', type=Path, metavar='REPORT')
    parser.add_argument('--ui-check', type=Path, metavar='REPORT')
    parser.add_argument('--apply', type=Path, metavar='SOURCE')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    report = args.self_test or args.ui_check or args.report
    try:
        if args.self_test:
            _, m = verify_payload()
            result = dict(success=True, version=VERSION, frozen=bool(getattr(sys, 'frozen', False)),
                payload_verified=True, decoder_runs=True, source_sha256=m['source']['sha256'], output_sha256=m['target']['sha256'])
        elif args.ui_check:
            window = build_window(hidden=True)
            window.update_idletasks()
            result = dict(success=True, version=VERSION, frozen=bool(getattr(sys, 'frozen', False)),
                native_tk_window_created=True, title=window.title(), minsize=list(window.minsize()))
            window.destroy()
        elif args.apply:
            if not args.output:
                raise PatchError('--output으로 새 저장 경로를 지정해 주세요.')
            result = patch(args.apply, args.output)
        else:
            build_window().mainloop()
            return 0
    except Exception as error:
        result = dict(success=False, version=VERSION, frozen=bool(getattr(sys, 'frozen', False)), error=str(error))
        status = 1
    else:
        status = 0
    if report:
        report.write_text(json.dumps(result, ensure_ascii=False, indent=2), 'utf-8')
    if sys.stdout:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    return status

if __name__ == '__main__':
    raise SystemExit(main())
