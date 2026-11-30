import unittest, tempfile, os, json
from pathlib import Path
import before, after, extended

class SearchTests(unittest.TestCase):
    def test_comparison(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp); docs=base/'docs'; docs.mkdir(); empty=base/'empty'; empty.mkdir()
            for name,content,stamp in [('biology.txt','cell DNA cell',100),('programming.txt','python cell',200),('physics.txt','energy force',300)]:
                p=docs/name; p.write_text(content); os.utime(p,(stamp,stamp))
            cases=[('정상',docs,'cell','relevance',[('biology.txt',2),('programming.txt',1)]),('파일명',docs,'cell','name',[('biology.txt',2),('programming.txt',1)]),('대문자',docs,'CELL','relevance',[('biology.txt',2),('programming.txt',1)]),('결과 없음',docs,'zzz','name',[]),('빈 폴더',empty,'cell','name',[]),('빈 검색어',docs,' ','name','빈 검색어'),('잘못된 경로',base/'missing','cell','name','존재하지 않는 폴더'),('잘못된 정렬',docs,'cell','bad','지원하지 않는 정렬 방식'),('최신순',docs,'cell','recent',[('programming.txt',1),('biology.txt',2)])]
            for label,folder,key,mode,expected in cases:
                records=[]
                for mod in (before,after,extended):
                    with self.subTest(case=label,version=mod.__name__):
                        h=base/(mod.__name__+'.json'); h.write_text('[]'); initial=h.read_bytes()
                        exp='지원하지 않는 정렬 방식' if mode=='recent' and mod!=extended else expected
                        if isinstance(exp,str):
                            with self.assertRaises(ValueError) as caught: mod.run(folder,key,mode,h,'fixed')
                            actual=str(caught.exception); self.assertEqual(actual,exp); self.assertEqual(h.read_bytes(),initial)
                        else:
                            result=mod.run(folder,key,mode,h,'fixed'); actual=[(r['name'],r['count']) for r in result]; self.assertEqual(actual,exp)
                            expected_rows=[dict(name=n,count=c,mtime={'biology.txt':100.0,'programming.txt':200.0,'physics.txt':300.0}[n]) for n,c in exp]; self.assertEqual(result,expected_rows); self.assertEqual(json.loads(h.read_text()),[dict(keyword=key,mode=mode,results=expected_rows,time='fixed')])
                        records.append(h.read_bytes()); print(label,mod.__name__,'예상:',exp,'실제:',actual,'PASS',flush=True)
                if mode!='recent': self.assertEqual(records[0],records[1]); self.assertEqual(records[1],records[2])
    def test_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            docs = base / 'docs'; docs.mkdir()
            for name, body, stamp in [('biology.txt','cell cell',100),('programming.txt','cell',200)]:
                p = docs / name; p.write_text(body, encoding='utf-8'); os.utime(p,(stamp,stamp))
            b = dict(name='biology.txt',count=2,mtime=100.0)
            p = dict(name='programming.txt',count=1,mtime=200.0)
            histories = []
            for mod in (before, after, extended):
                h = base / (mod.__name__ + '.json')
                expected = []
                for key, mode, rows in [('cell','relevance',[b,p]),('zzz','name',[])]:
                    self.assertEqual(mod.run(docs,key,mode,h,'fixed'),rows)
                    expected.append(dict(keyword=key,mode=mode,results=rows,time='fixed'))
                    self.assertEqual(json.loads(h.read_text()),expected)
                    print(mod.__name__, '누적 저장 예상/실제 일치:', json.dumps(expected,ensure_ascii=False),flush=True)
                initial = h.read_bytes()
                with self.assertRaises(ValueError) as caught:
                    mod.run(docs,' ','name',h,'fixed')
                self.assertEqual(str(caught.exception),'빈 검색어')
                self.assertEqual(h.read_bytes(),initial)
                print(mod.__name__,'기존 이력 오류 후 불변 PASS',flush=True)
                histories.append(initial)
                if mod is extended:
                    self.assertEqual(mod.run(docs,'cell','recent',h,'fixed'),[p,b])
                    expected.append(dict(keyword='cell',mode='recent',results=[p,b],time='fixed'))
                    self.assertEqual(json.loads(h.read_text()),expected)
                    print('extended 최신순 누적 저장 예상/실제 일치:',json.dumps(expected,ensure_ascii=False),flush=True)
            self.assertEqual(histories[0],histories[1]); self.assertEqual(histories[1],histories[2])

if __name__=='__main__': unittest.main()

