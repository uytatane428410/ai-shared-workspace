import bpy as b, math as m, sys, os
sys.path.insert(0,os.getcwd())
from cues import shots
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='BLENDER_WORKBENCH'
s.render.resolution_x,s.render.resolution_y=900,450
s.display.shading.color_type='MATERIAL'
s.display.shading.show_cavity=True
s.display.render_aa='FXAA'
s.render.film_transparent=True
b.ops.object.camera_add(location=(0,0,16))
cam=s.camera=b.context.object
cam.data.lens=31
pool=[]
for color in [(0.04,.75,.57),(.1,.38,1),(1,.63,.05),(1,.045,.16),(.14,.32,.46),(.74,.9,1)]:
 mat=b.data.materials.new('color')
 mat.diffuse_color=(*color,1)
 b.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=14)
 o=b.context.object
 o.data.materials.append(mat)
 b.ops.object.shade_smooth()
 o.hide_render=True
 pool.append([o])
def ball(x,y,r,c=0,z=0):
 i=used[c]
 if i==len(pool[c]):
  obj=pool[c][0].copy()
  s.collection.objects.link(obj)
  pool[c].append(obj)
 obj=pool[c][i]
 obj.hide_render=False
 obj.location=x,y,z
 obj.scale=(r,r,r) if type(r)!=tuple else r
 used[c]+=1
def membrane(y):
 for i in range(-17,18):
  for j in [-1,1]:ball(i*.51,y+j*.24,.265,4,.2*m.cos(i))
def virus(x,y,r):
 ball(x,y,r,1)
 for i in range(16):
  a=i*m.pi/8
  ball(x+r*m.cos(a),y+r*m.sin(a),r*.16,0)
def ease(a,b):
 u=max(0,min(1,(t-a)/(b-a)))
 return u*u*(3-2*u)
times=[float(l.split()[0]) for l in open('timing.tsv',encoding='utf8')]
for n,(a,h,*_) in enumerate(shots):
 start,end=times[a],times[h]
 for k in range(m.ceil(start*4),m.ceil(end*4)):
  t=(k/4-start)/(end-start)
  p=ease(0,.48)
  q=ease(.5,.88)
  used=[0]*6
  cam.location=(.55*m.sin(k/31),0,17-1.6*t)
  cam.rotation_euler.y=m.atan(cam.location.x/cam.location.z)
  if n>=18:
   # Advance along the optical axis through a sectional view.
   cam.location.z=19-14*ease(0,1)
   cam.data.clip_start=.15
   for j in range(2):
    for i in range(72):
     u=i*m.pi/36
     ball(6*m.cos(u),3.6*m.sin(u),.32,4,11+j*.58)
   for i in range(-15,16):
    x=i*.41
    if n==20:
     for sign in [-1,1]:
      ball(x,sign*.66*m.sin(i*.52),.21,0 if sign==1 else 1,sign*.66*m.cos(i*.52))
    elif n==18:
     for sign in [-1,1]:ball(x,sign*2.9,.23,4)
     ball(2*m.sin(i*4+t),1.1*m.cos(i*5+t),.09,2)
    else:ball(x,.43*m.sin(i*.59),.21,0)
  elif n<3:
   membrane(-2)
   ball(-.7,-.83,(.27,1,.32),1)
   ball(.7,-1.15,(.45,.82,.45))
   y=2.85-1.56*p
   if n==0:y-=2.5*ease(.6,.96)
   virus(-.55+.55*ease(.3,.6),y,1.12)
   ball(0,y,.59,2,1.1+q)
   if n==1:ball(4-3.3*p,-.68,.43,3,.43)
   if n==2:
    ball(0,-.47,(.14,.75,.16),5,.27)
    ball(3-3*p,-.4,(.49,.19,.22),3,.6)
  elif n<5:
   for i in range(60):
    u=i*m.pi/30
    ball(6.5*m.cos(u),3.92*m.sin(u),.32,4)
   for i in range(-10,11):
    if abs(i)>1:ball(i*.42,-.65,.24)
   for x in [-.69,.69]:ball(x,-.6,(.36,1,.54),1)
   if n==4:ball(3*(1-p),.15,.52,3,.23)
   for i in range(1+int(19*(p if n==3 else 1))):
    ball(4.5*m.sin(i*7+t),1.9+.68*m.cos(i*9+t*5),.145,2)
   for i in range(4):
    v=(t*2+i/4)%1
    ball(0,2-v*(5 if n==3 else 1.27),.17,2)
  elif n in (5,6,9,10,11):
   stop=n in (6,9,11)
   travel=ease(.56,1) if n==5 else 0
   if n==5:
    for i in range(48):
     u=i*m.pi/24
     ball(11-10*travel+6*m.cos(u),4*m.sin(u),.36,4,-1)
    cam.location.z-=3*travel
   for i in range(21):
    x=(i-10)*.45
    ball(x,.52+3*travel,.25,0,.34*m.sin(i))
    if i<=int((12 if stop else 20)*ease(0,.58 if stop else .85)):
     ball(x,-.5,.25,1,.34*m.cos(i))
   if stop:ball(4.4-3.05*q,-2.6+2.1*q,.3,3)
  elif n==7:
   for i in range(-12,13):
    for j in [-1,1]:ball(.45*i,-1.8+j*.43*m.sin(i*.7),.24,0,j*.43*m.cos(i*.7))
   for i in range(6):ball(0,3.6-i*.43-p,.24,1)
   for x in [-.75,.75]:ball(x,.1,.71,4)
   ball(4-4*p,-.36,.49,3,.55)
  elif n==8:
   ball(-1,0,1,3)
   for i in range(3):
    u=ease(i*.32,i*.32+.29)
    ball(5+i-(4.6+i*.16)*u,2.4*(1-u),.43,2)
  elif n<16:
   cut=n in (12,14)
   ix=7 if n<14 else 11
   if n==15:
    for i in range(50):ball(5.9*m.cos(i*m.pi/25),3.6*m.sin(i*m.pi/25),.33,4)
   for i in range(22):
    shift=q if cut and i<ix else 0
    ball((i-ix+.5)*.4-.55*shift if n>=14 else (i-10)*.4-.55*shift,-.55-1.6*shift,.38 if i==0 and n<14 else .215,2 if i==0 and n<14 else 0,.15*m.sin(i))
   for x in [-.48,.48]:ball(x+(-1.4 if n<14 else 0),2.5-p*(2.38 if cut else 1.5),(.51,.8,.6),1)
   if not cut:ball(4*(1-p)+(-1.4 if n<14 else 0),.22,.46,3,.4)
  else:
   membrane(-2.45)
   rise=ease(0,.52) if n==16 else 1
   virus(0,-2+2.45*rise+(2.1*q if n==16 else 0),1.18)
   for i in range(4):ball(0,-1.98+.3*i,.18,2 if i==3 else 5)
   ball(3-2.45*rise,-1.18,.43,1,.32)
   if n==17:ball(3-2.75*p,-1.13,.29,3,.75)
  for j,arr in enumerate(pool):
   for obj in arr[used[j]:]:obj.hide_render=True
  s.render.filepath=os.path.abspath('motion%d.png'%k)
  b.ops.render.render(write_still=True)
