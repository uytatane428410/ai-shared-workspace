import urllib.request as u,urllib.parse as p,json,wave,io,re,pathlib
rows=[]
for i,line in enumerate(pathlib.Path("台本.md").read_text(encoding="utf8").split("## ナレーション\n")[1].split("\n\n")[0].splitlines()):
 for s in re.findall("（間.秒）|[^。]+。",line):
  if s.startswith("（間"): a=bytes(48000*int(s[2]))
  else:
   url="http://127.0.0.1:50021/"
   q=json.load(u.urlopen(url+"audio_query?speaker=3&text="+p.quote(s),b""))
   q["speedScale"]=1.5
   a=wave.open(io.BytesIO(u.urlopen(u.Request(url+"synthesis?speaker=3",json.dumps(q).encode(),{"Content-Type":"application/json"})).read())).readframes(9999999)
  open(str(len(rows))+".pcm","wb").write(a)
  rows.append([i,s,len(a)//2])
  print(len(rows),flush=True)
json.dump(rows,open("rows.json","w"))
