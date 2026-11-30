import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from extended import run

root = tk.Tk()
root.title('개인 자료 검색')
root.geometry('650x420')

folder = tk.StringVar(value=str(Path(__file__).parent / 'sample_data'))
keyword = tk.StringVar()
mode = tk.StringVar(value='일치도순')

for label, var in [('폴더', folder), ('검색어', keyword)]:
    ttk.Label(root, text=label).pack()
    ttk.Entry(root, textvariable=var, width=70).pack()

ttk.Button(
    root,
    text='폴더 선택',
    command=lambda: folder.set(filedialog.askdirectory() or folder.get())
).pack()

ttk.Combobox(
    root,
    textvariable=mode,
    values=['파일명순', '일치도순', '최신순'],
    state='readonly'
).pack()

tree = ttk.Treeview(root, columns=('name', 'count'), show='headings')
tree.heading('name', text='파일명')
tree.heading('count', text='등장 횟수')

def search():
    try:
        sort_map = {
            '파일명순': 'name',
            '일치도순': 'relevance',
            '최신순': 'recent'
        }

        rows = run(
            folder.get(),
            keyword.get(),
            sort_map[mode.get()],
            Path(__file__).parent / 'history.json'
        )

        tree.delete(*tree.get_children())

        for r in rows:
            tree.insert('', 'end', values=(r['name'], r['count']))

        status.set(f'검색 결과 {len(rows)}건 / 이력 저장 완료')

    except (ValueError, OSError) as e:
        messagebox.showerror('오류', str(e))

ttk.Button(root, text='검색', command=search).pack()
tree.pack(fill='both', expand=True)

status = tk.StringVar()
ttk.Label(root, textvariable=status).pack()

root.mainloop()