import urllib.request as u,urllib.parse as p,json,re,wave,io
def post(path,data=None):
 return u.urlopen(u.Request('http://127.0.0.1:50021/'+path,data=b'' if data is None else json.dumps(data).encode(),headers={'Content-Type':'application/json'})).read()
w=wave.open('tmp.wav','wb');w.setparams((1,2,24000,0,'NONE',''))
f=open('timing.tsv','w',encoding='utf8')
for i,c in enumerate(open('script.md',encoding='utf8').read().split('## 第')[1:]):
 for t in re.split('(?<=[。？])',c.splitlines()[3]):
  if t.startswith('（4秒の間）'):w.writeframes(bytes(192000));t=t[6:]
  if not t:continue
  s=t.replace("NS3/4A","エヌエスサンヨンエー")
  for a,b in zip('脱殻 国試 吸着 逆転写 組み込み 成熟 放出'.split(),'ダッカク コクシ キュウチャク ギャクテンシャ クミコミ セイジュク ホウシュツ'.split()):s=s.replace(a,b)
  q=json.loads(post('audio_query?speaker=3&text='+p.quote(s)));q['speedScale']=1.5
  print(w.tell()/24000,i,t,q['kana'],sep='\t',file=f,flush=True)
  w.writeframes(wave.open(io.BytesIO(post('synthesis?speaker=3',q))).readframes(9999999))
w.close()

