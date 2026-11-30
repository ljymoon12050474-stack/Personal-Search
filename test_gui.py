"""GUI integration check; run under a desktop or Xvfb. Uses a temporary copy."""
import json
import os
from pathlib import Path
import runpy
import shutil
import sys
import tempfile
import tkinter as tk
from tkinter import messagebox, ttk

source = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    for name in ('app.py', 'extended.py', 'after.py', 'common.py'):
        shutil.copy2(source / name, base / name)
    data = base / 'sample_data'
    data.mkdir()
    for name, text, mtime in [('biology.txt', 'cell DNA cell', 100), ('programming.txt', 'python cell', 200), ('physics.txt', 'energy force', 300)]:
        p = data / name
        p.write_text(text, encoding='utf-8')
        os.utime(p, (mtime, mtime))
    sys.path.insert(0, str(base))
    original_loop, original_error = tk.Tk.mainloop, messagebox.showerror
    errors = []
    try:
        tk.Tk.mainloop = lambda self: None
        messagebox.showerror = lambda title, msg: errors.append((title, msg))
        ns = runpy.run_path(str(base / 'app.py'))
        root = ns['root']
        root.update()
        button = next(w for w in root.winfo_children() if isinstance(w, ttk.Button) and w.cget('text') == '검색')
        def check(keyword, mode, expected):
            ns['keyword'].set(keyword)
            ns['mode'].set(mode)
            button.invoke()
            root.update()
            rows = [(str(v[0]), int(v[1])) for v in (ns['tree'].item(i, 'values') for i in ns['tree'].get_children())]
            status = ns['status'].get()
            assert rows == expected, (rows, expected)
            assert status == f'검색 결과 {len(expected)}건 / 이력 저장 완료', status
            print(f'{keyword} / {mode}: {rows}; {status} PASS')
        b, p = ('biology.txt', 2), ('programming.txt', 1)
        check('cell', '파일명순', [b, p])
        check('cell', '일치도순', [b, p])
        check('cell', '최신순', [p, b])
        check('zzz', '일치도순', [])
        history = base / 'history.json'
        old = history.read_bytes()
        ns['keyword'].set(' ')
        button.invoke()
        assert errors == [('오류', '빈 검색어')], errors
        assert history.read_bytes() == old
        print('공백 검색어: 오류 / 빈 검색어; 이력 불변 PASS')
        entries = json.loads(old)
        assert [(e['keyword'], e['mode'], [(r['name'], r['count']) for r in e['results']]) for e in entries] == [('cell','name',[b,p]),('cell','relevance',[b,p]),('cell','recent',[p,b]),('zzz','relevance',[])]
        print('JSON: 정상 4회 누적, 오류 시 추가 저장 없음 PASS')
    finally:
        if 'root' in locals(): root.destroy()
        tk.Tk.mainloop = original_loop
        messagebox.showerror = original_error
print('GUI integration: OK')
