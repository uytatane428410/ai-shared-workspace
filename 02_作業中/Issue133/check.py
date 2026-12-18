import sys,types
import numpy as np,av,torch
class Encoding:
 def __init__(self,mergeable_ranks,special_tokens,**kw):
  self.rank=mergeable_ranks
  self.special_tokens_set=special_tokens
  self.eot_token=special_tokens['<|endoftext|>']
  self.v={v:k for k,v in mergeable_ranks.items()}
  self.v.update({v:k.encode() for k,v in special_tokens.items()})
 def encode_single_token(self,s):return self.special_tokens_set[s]
 def decode(self,ids,**kw):return b''.join(self.v[i] for i in ids).decode(errors='replace')
 def encode(self,s,**kw):
  a=[bytes([i]) for i in s.encode()]
  while len(a)>1:
   r,i=min((self.rank.get(x+y,10**9),i) for i,(x,y) in enumerate(zip(a,a[1:])))
   if r==10**9:break
   a[i:i+2]=[a[i]+a[i+1]]
  return [self.rank[x] for x in a]
sys.modules['tiktoken']=types.SimpleNamespace(Encoding=Encoding)
sys.modules['numba']=types.SimpleNamespace(jit=lambda **kw:lambda f:f)
import whisper
model=whisper.load_model('E:/AIStudio/apps/Whisper/models/large-v3-turbo.pt',device='cuda')
print('ready',flush=True)
import time,os
while not os.path.exists('voice.mp3'):time.sleep(2)
time.sleep(1)
rs=av.AudioResampler(format='flt',layout='mono',rate=16000)
a=np.concatenate([x.to_ndarray()[0] for f in av.open('voice.mp3').decode(audio=0) for x in rs.resample(f)])
r=model.transcribe(a,language='ja',temperature=0,condition_on_previous_text=False)
with open('asr.txt','w',encoding='utf8') as f:
 for x in r['segments']:print(round(x['start'],2),x['text'],file=f)
