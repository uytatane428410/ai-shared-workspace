from PIL import Image
import numpy as np,av
exec(open('audio.py').read().split('x=np.frombuffer')[0])
xs=[]
for name in ['voice.mp3','part1.mp4','part2.mp4','part3.mp4']:
 a=av.open(name)
 x=np.concatenate([f.to_ndarray()[0] for f in a.decode(audio=0)])
 print(name,len(x)/24000,a.duration/1e6)
 if name.endswith('mp4'):
  xs.append(x)
  a=av.open(name)
  f=next(a.decode(video=0))
  print(f.width,f.height,f.key_frame)
  if len(xs)==1:
   for f in a.decode(video=0):
    if f.time>=83:
     f.to_image().resize((864,486)).save('frame.jpg')
     break
 else:meter((x*32767).astype('int16'))
meter((np.concatenate(xs)*32767).astype('int16'))
