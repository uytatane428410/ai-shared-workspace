import av,json,wave,sys,numpy as np
from av.filter.loudnorm import stats
from pathlib import Path
w=Path(__file__).parent
a=json.loads((w/'a.json').read_text())
def measure(file):
 with av.open(str(w/file)) as c:
  d=json.loads(stats('i=-17:tp=-1:lra=7',c.streams.audio[0]))
  print(file,d['input_i'],d['input_tp'])
  return float(d['input_i'])
def audio(c,codec,x):
 st=c.add_stream(codec,rate=24000)
 st.layout='mono'
 st.bit_rate=96000
 for k in range(0,len(x),24000):
  f=av.AudioFrame.from_ndarray(x[None,k:k+24000],format='s16',layout='mono')
  f.sample_rate=24000
  for p in st.encode(f):c.mux(p)
 for p in st.encode():c.mux(p)
if __name__=='__main__':
 z=[]
 for n,(_,s,y) in enumerate(a):
  if s.startswith('（'):z.append(np.zeros(int(y*24000),np.int16))
  else:
   with wave.open(str(w/f'{n}.wav')) as f:z.append(np.frombuffer(f.readframes(f.getnframes()),np.int16))
 x=np.concatenate(z)
 with av.open(str(w/'raw.wav'),'w') as c:audio(c,'pcm_s16le',x)
 x=np.clip(x*10**((-17-measure('raw.wav'))/20),-28500,28500).astype(np.int16)
 np.save(w/'x',x)
 with av.open(str(w/'171.mp3'),'w') as c:audio(c,'libmp3lame',x)
 measure('171.mp3')
