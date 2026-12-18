import av,numpy as np,wave
from fractions import Fraction
def meter(x):
 g=av.filter.Graph()
 a=g.add_abuffer(sample_rate=24000,format='s16',layout='mono',time_base=Fraction(1,24000))
 b=g.add('loudnorm','I=-17:TP=-1.5:LRA=7:print_format=json')
 end=g.add('abuffersink');a.link_to(b);b.link_to(end);g.configure()
 av.logging.set_level(av.logging.INFO)
 with av.logging.Capture() as logs:
  for i in range(0,len(x),24000):
   f=av.AudioFrame.from_ndarray(x[None,i:i+24000],format='s16',layout='mono');f.sample_rate=24000;f.pts=i
   a.push(f)
   try:
    while True:end.pull()
   except BlockingIOError:pass
  a.push(None)
  try:
   while True:end.pull()
  except EOFError:pass
  del a,b,end,g
 print(logs[-1] if logs else 'empty')
x=np.frombuffer(wave.open('tmp.wav').readframes(99999999),'<i2')
print(len(x)/24000,max(abs(x)))
meter(x)
x=(25500*np.tanh(x.astype(float)*3.05/25500)).astype('int16')
with av.open('voice.mp3','w') as o:
 s=o.add_stream('libmp3lame',rate=24000);s.layout='mono';s.bit_rate=96000
 for i in range(0,len(x),24000):
  f=av.AudioFrame.from_ndarray(x[None,i:i+24000],format='s16',layout='mono');f.sample_rate=24000
  o.mux(s.encode(f))
 o.mux(s.encode())
meter((np.concatenate([f.to_ndarray()[0] for f in av.open('voice.mp3').decode(audio=0)])*32767).astype('int16'))

