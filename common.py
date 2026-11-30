from pathlib import Path
import json
from datetime import datetime

def validate_input(folder, keyword, mode, modes):
    if not keyword.strip(): raise ValueError('빈 검색어')
    if not Path(folder).is_dir(): raise ValueError('존재하지 않는 폴더')
    if mode not in modes: raise ValueError('지원하지 않는 정렬 방식')

def load_documents(folder):
    return [(p.name,p.read_text(encoding='utf-8'),p.stat().st_mtime) for p in sorted(Path(folder).glob('*.txt')) if p.is_file()]

def search_documents(documents, keyword):
    return [dict(name=n,count=c,mtime=m) for n,t,m in documents if (c:=t.casefold().count(keyword.casefold()))]

def save_history(path, keyword, mode, results, now=None):
    p=Path(path)
    history=json.loads(p.read_text(encoding='utf-8')) if p.exists() else []
    history.append(dict(keyword=keyword,mode=mode,results=results,time=now or datetime.now().isoformat()))
    p.write_text(json.dumps(history,ensure_ascii=False,indent=2),encoding='utf-8')

def display_results(results):
    print(f'검색 결과 {len(results)}건')
    for r in results: print(r['name'],r['count'])

def cli(run):
    try:
        display_results(run(input('폴더: '),input('검색어: '),input('정렬(name/relevance/recent): '),'history.json'))
    except (ValueError,OSError) as e: print('오류:',e)
