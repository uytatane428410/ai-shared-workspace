import av,numpy as np,json,os
rows=json.load(open("rows.json"))
def norm(x):
 g=av.filter.Graph()
 src=g.add_abuffer(sample_rate=24000,format="s16",layout="mono",time_base="1/24000")
 f=g.add("loudnorm","I=-17:TP=-2:LRA=11:print_format=json")
 out=g.add("aformat","sample_fmts=s16:sample_rates=24000:channel_layouts=mono")
 sink=g.add("abuffersink")
 g.link_nodes(src,f,out,sink);g.configure()
 av.logging.set_level(av.logging.INFO)
 a=[]
 with av.logging.Capture(local=False) as logs:
  for i in range(0,len(x)+4096,4096):
   y=None
   if i<len(x):
    y=av.AudioFrame.from_ndarray(x[None,i:i+4096],format="s16",layout="mono");y.sample_rate=24000;y.pts=i
   src.push(y)
   while True:
    try:a.append(sink.pull().to_ndarray().ravel())
    except (av.error.BlockingIOError,av.error.EOFError):break
  del g,src,f,out,sink
  import gc;gc.collect()
 print(str(logs)[-600:])
 return np.concatenate(a)
x=np.concatenate([np.fromfile(f"{i}.pcm","<i2") for i in range(len(rows))])
print(len(x)/24000)
y=norm(x)
print(len(y)/24000,max(abs(y.astype(float))))
y=np.rint(y*1.115).astype("int16")
for name,codec in [('final.mp3','libmp3lame'),('final.m4a','aac')]:
 with av.open(name,'w') as c:
  st=c.add_stream(codec,rate=24000);st.layout='mono';st.bit_rate=96000
  for i in range(0,len(y),4096):
   z=av.AudioFrame.from_ndarray(y[None,i:i+4096],format='s16',layout='mono');z.sample_rate=24000;z.pts=i
   c.mux(st.encode(z))
  c.mux(st.encode())
 with av.open(name) as c:
  norm(np.concatenate([np.clip(f.to_ndarray().ravel()*32768,-32768,32767).astype('int16') for f in c.decode(audio=0)]))
