from pathlib import Path
import os, av, math, subprocess, hashlib
from PIL import Image,ImageDraw,ImageOps
import numpy as np
from functools import lru_cache
from math import sin,cos,pi
here=Path(__file__).resolve().parent
base=here.parents[1]/'01_入力'/'素材'
os.chdir(Path(os.environ['TEMP'])/'uevirus1220')
dest=Path('virus_textless223b.mp4')
assert not dest.exists()
models={}
for name,num in [('1BNA','0098'),('1HVR','0100'),('1NN2','0099')]:
 f=base/'models'/(name+'.cif')
 assert hashlib.sha256(f.read_bytes().replace(b'\r\n',b'\n')).hexdigest() in (base/'台帳'/('MAT-'+num+'.md')).read_text('utf8').lower()
 rows=[l.split() for l in f.read_text().splitlines() if l.startswith(('ATOM ','HETATM '))]
 rows=[r for r in rows if r[0]=='ATOM' or r[5] in ('CSO','XK2')]
 xyz=np.array([r[10:13] for r in rows],float)
 xyz-=xyz.mean(0)
 models[name]=(xyz*285/np.linalg.norm(xyz,axis=1).max(),[r[5]=='XK2' for r in rows])
V,G,E,D,M,P='#ff794b','#ffdd63','#65efae','#f456c1','#43bfd9','#c6a1ff'
@lru_cache(None)
def sprite(r,c):
 y,x=np.mgrid[-r:r+1,-r:r+1]/r
 z=np.sqrt(np.maximum(0,1-x*x-y*y))
 l=np.maximum(0,.75*z-.42*x-.5*y)
 rgb=np.array(list(bytes.fromhex(c[1:])))
 return Image.fromarray(np.clip(np.dstack(((.38+.65*l[:,:,None])*rgb+100*l[:,:,None]**20,255*(z>0))),0,255).astype('uint8'))
def ball(x,y,r,c):
 b=sprite(r,c)
 im.paste(b,(round(x)-r,round(y)-r),b)
def line(points,c,w=12):d.line(points,c,w,joint='curve')
def drug(x,y):
 for i in range(3):ball(x+34*cos(i*2*pi/3),y+34*sin(i*2*pi/3),39,D)
def strand(x,y,q=1):
 for i in range(int(19*q)):ball(x-116+i*13,y+27*sin(i*.63+t*2),12,G)
def virus(x,y,gap=0,core=True):
 for i in range(24):
  a=i*pi/12
  X=x+(gap if cos(a)>.01 else -gap if cos(a)<-.01 else 0)
  if gap and abs(cos(a))<.01:continue
  if i%2==0:
   line([(X+135*cos(a),y+135*sin(a)),(X+195*cos(a),y+195*sin(a))],V,18)
   ball(X+195*cos(a),y+195*sin(a),25,V)
  ball(X+142*cos(a),y+142*sin(a),26,V)
 if core:strand(x,y)
def enzyme(x,y,q):
 for sign in [-1,1]:
  for i in range(6):
   ball(x+sign*(27+i*(15-14*q)),y+i*17,34,E)
def model(name):
 xyz,lig=models[name]
 x,y,z=xyz.T
 a=t*.63
 X=1490+x*cos(a)+z*sin(a)
 Z=z*cos(a)-x*sin(a)
 for i in Z.argsort():
  r=22 if name=='1BNA' else 11
  ball(X[i],540+y[i],r,D if lig[i] else G if name=='1BNA' else E)
def clamp(x):return max(0,min(x,1))
@lru_cache(3)
def shot(file):
 return ImageOps.colorize(Image.open(file).convert('L'),'#041126','#c1fff5',mid='#136481',midpoint=90).resize((1920,1080))
cuts=[0,8,16,22,32.2,43.8,52.7,65.1,77,87.9,101.6,117,121.1,133.3,138.3,145.9,157.9,168,177.7,189.2,194,198,202,206,211.8,222.7,232.5,242.2,246]
modes='camera bind copy tour bind block enter open closed copy halt copy halt copy halt cut jam release stuck block halt jam stuck tour halt halt stuck back'.split()
def draw(sec):
 global t,im,d
 t=sec
 j=sum(t>=c for c in cuts)-1
 u=(t-cuts[j])/(cuts[j+1]-cuts[j])
 mode=modes[j]
 if mode in ('camera','back','tour'):
  if mode=='tour':return shot('cam%03d.png'%round(268*u))
  return shot('cut218_%03d.png'%round(48*(1-u if mode=='back' else u)))
 im=Image.new('RGB',(1920,1080),'#07172b')
 d=ImageDraw.Draw(im)
 for i in range(100):ball((i*723+20*sin(t+i))%1920,(i*313+t*6)%1080,6+i%10,'#16405a')
 def step(a,b):return clamp((u-a)/(b-a))
 if mode in ('bind','block','enter','open','closed'):
  block=mode=='block'
  inside=mode in ('open','closed')
  wrap=1 if inside else step(.32,.94) if mode=='enter' else 0
  y=390+wrap*275
  if not inside:
   for x in range(0,1940,24):
    ball(x,730+wrap*220*math.exp(-((x-960)/240)**2),22,M)
   line([(960,730+220*wrap),(960,668+275*wrap)],M,32)
   d.arc((913,560+275*wrap,1007,654+275*wrap),0,180,M,20)
  for i in range(round(80*wrap)):
   a=pi/2+(-1)**i*(i//2)*pi/40
   ball(960+285*cos(a),y+285*sin(a),18,M)
  if block:drug(960,590-490*(1-step(0,.34)))
  if not inside:
   p=step(.16,.7) if not wrap else 1
   if mode=='enter':p=step(0,.3)
   virus(960-610*(1-p),y-215*(1-p)-(112+100*step(.74,1) if block else 0))
  else:
   q=step(.18,.65) if mode=='open' else 0
   virus(960,y,195*q,False)
   strand(960+425*step(.59,1),y-405*step(.59,1))
   if not q and mode=='closed':drug(960,380*step(0,.3))
 elif mode in ('copy','halt'):
  stop=mode=='halt'
  if j==9:model('1BNA')
  for i in range(90):ball(620+440*cos(i*pi/45),540+420*sin(i*pi/45),16,M)
  strand(620+680*(1-step(0,.24)),345-105*(1-step(0,.24)))
  for i in range(3):
   q=step(.24+i*.23,.46+i*.23)
   if stop:q=min(.48,q) if i==0 else 0
   strand(620,490+i*140,q)
   if 0<q<1:enzyme(507+236*q,390+i*140,.6)
  if stop:drug(690,490-440*(1-step(.17,.34)))
 elif mode in ('cut','jam'):
  jam=mode=='jam'
  model('1HVR')
  q=step(.48,.94)

  strand(620,310,1-step(.12,.32))
  for i in range(20):
   if i>=20*step(0,.3):continue
   x=240+i*40
   a=i*pi/10
   if not jam:x+=(1 if i>=10 else -1)*70*step(.45,.54)
   b=step(.56,.94)
   ball(x*(1-b)+(620+(i-10)*12 if jam else 620+95*cos(a))*b,(510-160*(1-step(i*.012,i*.012+.08)))*(1-b)+(700 if jam else 700+95*sin(a))*b,22,P)
  enzyme(620,120+300*step(.12,.42)-260*q,0 if jam else step(.38,.47))
  if jam:drug(620,510*step(0,.27))
  if q:
   virus(620,700,420*(1-q),False)
   strand(620,700-520*(1-q),q)
 else:
  stuck=mode=='stuck'
  model('1NN2')
  b=step(0,.38)
  y=870-405*b-(0 if stuck else 470*step(.68,1))
  for x in range(0,1940,23):ball(x,860-165*sin(pi*b)*math.exp(-((x-620)/220)**2),21,M)
  if stuck or u<.68:line([(620,855),(620,y+144)],G,18)
  else:line([(620,855),(620,770)],G,18)
  virus(620,y)
  for side in [-1,1]:
   for k in range(19):
    a=k*pi/18
    ball(620+side*(205*sin(a)+40*(1-b)),860-(860-y+200)*k/18+400*step(.36,.55),13,M) if u<.55 else None
  enzyme(920-300*step(.35,.62),665,0 if stuck else step(.6,.68))
  if stuck:drug(620,730*step(.18,.49))
 return im
temps=[]
with av.open('track216.m4a') as src,av.open(str(dest),'w') as out:
 v=out.add_stream('libx264',rate=10)
 v.width,v.height,v.pix_fmt=1920,1080,'yuv420p'
 v.options={'preset':'veryfast','crf':'17'}
 audio=out.add_stream_from_template(src.streams.audio[0])
 packets=iter(src.demux(audio=0))
 p=next(packets)
 for i in range(2460):
  if i%30==0:
   temp=int(subprocess.check_output(['nvidia-smi','--query-gpu=temperature.gpu','--format=csv,noheader,nounits']))
   temps.append(temp)
   print(i,max(temps),flush=True)
   if temp>=80:raise RuntimeError('GPU')
  while p and p.dts is not None and float(p.dts*p.time_base)<=i/10:
   p.stream=audio;out.mux(p);p=next(packets,None)
  f=av.VideoFrame.from_image(draw(i/10));f.pts=i
  out.mux(v.encode(f))
 out.mux(v.encode())


