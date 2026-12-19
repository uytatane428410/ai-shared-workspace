import json,av,numpy as np,hashlib,os,time
from PIL import Image
rows=json.load(open("rows.json"))
ts=np.cumsum([0]+[r[2] for r in rows])
for i,(_,s,n) in enumerate(rows):
 if s.startswith("（"):assert n==int(s[2])*24000 and not any(open(str(i)+".pcm","rb").read())
print([(s,n) for _,s,n in rows if s.startswith("（")],flush=True)
for j in range(90):
 try:
  c=av.open("study.mp4");break
 except Exception:time.sleep(2)
v=c.streams.video[0]
print(v.width,v.height,v.frames,c.duration,c.streams.audio[0].duration)
want=[int(ts[next(k for k,r in enumerate(rows) if r[0]==i and r[1].startswith("（"))+1]/6000)+24 for i in range(1,13)]+[3,v.frames-3, int(ts[-10]/6000)]
out=Image.new("RGB",(1200,1125))
for k,f in enumerate(c.decode(video=0)):
 if k in want:
  j=want.index(k);out.paste(f.to_image().resize((400,225)),(j%3*400,j//3*225))
out.save("check.jpg",quality=90)
print(k+1)
for file in ["study.mp4","final.mp3","final.m4a"]:
 with av.open(file) as a:
  print(file,os.stat(file).st_size,hashlib.sha256(open(file,'rb').read()).hexdigest(),hashlib.sha256(b''.join(bytes(p) for p in a.demux(audio=0))).hexdigest())
