import re,json,wave,sys,urllib.request as u,urllib.parse as p
from pathlib import Path
w=Path(sys.argv[1])
s=Path(sys.argv[2]).read_text('utf8').split('## ナレーション全文')[1].split('## 読みカナ')[0].strip()
def post(url,data):
 return u.urlopen(u.Request('http://127.0.0.1:50021/'+url,data,{'Content-Type':'application/json'})).read()
a=[]
for i,b in enumerate(s.split('\n\n')):
 for x in re.findall('（間.秒）|[^（。？]+[。？]',b):
  f=w/f'{len(a)}.wav'
  if x.startswith('（'):
   a.append([i,x,int(x[2])]);continue
  if not f.exists():
   q=json.loads(post('audio_query?speaker=3&text='+p.quote(x),b''))
   q['speedScale']=1.5
   f.write_bytes(post('synthesis?speaker=3',json.dumps(q).encode()))
  with wave.open(str(f)) as h:a.append([i,x,h.getnframes()/h.getframerate()])
assert ''.join(r[1] for r in a)==s.replace('\n','')
(w/'a.json').write_text(json.dumps(a),'utf8')
