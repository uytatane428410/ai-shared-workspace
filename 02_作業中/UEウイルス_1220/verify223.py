from pathlib import Path
import av,os,hashlib
import scipy.signal as sig
import numpy as np
from PIL import Image
here=Path(__file__).resolve().parent
f=Path(os.environ['TEMP'])/'uevirus1220'/'virus_textless223b.mp4'
print(f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest())
samples=[4,14,21,26,42,49,63,75,82,99,108,120,128,137,142,156,166,177,186,193,197,201,205,210,219,230,241,244]
sheet=Image.new('RGB',(960,7*135))
with av.open(str(f)) as c:
 v=c.streams.video[0]
 print(c.duration,v.width,v.height,v.average_rate)
 for i,a in enumerate(c.decode(video=0)):
  if i in [10*t for t in samples]:
   j=samples.index(i//10)
   b=a.to_image()
   b.resize((640,360)).save(here/f'{i//10:03}.jpg',quality=86)
   sheet.paste(b.resize((240,135)),(j%4*240,j//4*135))
 print(i+1)
sheet.save(f.with_name('sheet223b.jpg'),quality=92)
with av.open(str(f)) as c:
 s=c.streams.audio[0]
 assert s.rate==48000 and s.channels==1
 x=np.concatenate([a.to_ndarray().flatten() for a in c.decode(audio=0)])
y=sig.lfilter([1.53512486,-2.69169619,1.19839281],[1,-1.69065929,.73248077],x)
y=sig.lfilter([1,-2,1],[1,-1.99004745,.99007225],y)
z=np.convolve((y[:len(y)//4800*4800].reshape(-1,4800)**2).mean(1),np.ones(4)/4,'valid')
z=z[z>10**(-69.309/10)]
print(len(x)/48000,-.691+10*np.log10(z[z>z.mean()/10].mean()),20*np.log10(abs(sig.resample_poly(x,4,1)).max()))

