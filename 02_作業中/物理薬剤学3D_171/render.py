import bpy as b,sys,random,subprocess
from math import *
from mathutils import Vector
from pathlib import Path
w=Path(sys.argv[-1])
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='BLENDER_WORKBENCH'
s.display.shading.color_type='OBJECT'
s.display.shading.show_cavity=True
s.render.film_transparent=True
s.render.resolution_x=1440
s.render.resolution_y=640
s.render.resolution_percentage=100
s.display.render_aa='5'
b.ops.object.camera_add(location=(0,-15,5))
cam=s.camera=b.context.object
cam.rotation_euler=(-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO'
with b.data.libraries.load(sys.argv[-2]) as (a,d):
 d.objects=['chemistry_set_beaker_med']
be=d.objects[0]
mesh=[]
for fn in [b.ops.mesh.primitive_uv_sphere_add,b.ops.mesh.primitive_cube_add]:
 fn()
 ob=b.context.object
 mesh.append(ob.data)
 b.data.objects.remove(ob,do_unlink=True)
colors=[(.03,.6,.85),(1,.46,.05),(.84,.96,1),(.12,.82,.48),(.85,.13,.23)]
def obj(x,z,r,c=0,y=0,k=0):
 o=b.data.objects.new('model',mesh[k])
 s.collection.objects.link(o)
 o.location=x,y,z
 o.scale=r if isinstance(r,tuple) else (r,)*3
 o.color=(*colors[c],1)
 return o
for i in range(1,12):
 for j in range(21):
  random.seed(4)
  t=j/20
  cam.data.ortho_scale=12
  if i==1:
   o=be.copy()
   s.collection.objects.link(o)
   o.parent=None
   o.rotation_euler=(0,0,0)
   o.scale=(2/max(v.co.z for v in o.data.vertices),)*3
   o.location=(-3.6,0,-1)
   o.color=(*colors[2],1)
   obj(-1.2,0,(1,1,.12))
   obj(1.2,0,.78,1)
   for n in range(85):obj(3.6+random.uniform(-.8,.8),random.uniform(-.8,.8),.2,2,random.random())
   cam.location.x=3.6*sin(2*pi*t-pi/2)*sin(pi*t)
   cam.data.ortho_scale=12-5*sin(pi*t)
  elif i==2:
   for n in range(16):
    if n!=11:obj(-4+n%4*.54,(n//4-1.5)*.54,.26,1)
   x=-2.38+3*t
   obj(x,.27,.28,4)
   for n in range(6):obj(x+.62*cos(n*pi/3),.27+.62*sin(n*pi/3),.16*t+.01)
   for n in range(9):
    for a in (3,4):obj(a,(n-4)*.42,.19,3)
   obj(1+2.5*t,-1,.29,2)
  elif i==3:
   x=2-4*t
   for l,h,c in [(-5,-3,1),(-3,x,3),(x,5,0)]:obj((l+h)/2,-1,((h-l)/2,.7,.28),c,k=1)
   for n in range(40):obj(-3+(x+3)*n/40,1.45-2*n/40,.07,2)
  elif i==4:
   for a,m in enumerate([1,2,4]):
    for n in range(m**3):
     u=lambda p:(p%m-(m-1)/2)*(1.8+t)/m
     obj(3.5*(a-1)+u(n),u(n//m),.86/m,2,u(n//m**2),1)
  elif i in [5,6]:
   obj(0,0,.88*t,1)
   for n in range(48):
    z=2*(n+.5)/48-1
    a=n*2.4+5*t
    v=Vector((sqrt(1-z*z)*cos(a),sqrt(1-z*z)*sin(a),z))
    p=Vector(((n%12-5.5)*.67,(n//12-1.5)*.55,0))*(1-t)+v*1.65*t
    obj(p.x,p.z,.18,0,p.y)
    for h in range(1,5):
     q=p-((v*t+Vector((0,0,t-1)))*h*.17)
     obj(q.x,q.z,.095,3,q.y)
   if i==6:
    for n in range(int(t*90)):obj(3.5+random.uniform(-1,1),random.uniform(-1,1),.14,2,random.random())
  elif i==7:
   c=int(t>=.5)
   obj(0,0,(4,.2,1.6),c,1,1)
   for n in range(10):obj(n%5*1.5-3,n//5*1.4-.7,.48,1-c)
  elif i==8:
   for x,r,h in [(-3,.8,.9),(0,1.45,.3)]:
    obj(x,-.65,(1.45,.9,.1),2,k=1)
    obj(x,-.55+h*.65,(r,.68,h))
   for n in range(4):
    obj(2+n*.65,0,(.18,.5,1.4),2,k=1)
    if n<3:obj(2.325+n*.65,1.4-1.4*t,(.14,.3,.01+1.4*t),k=1)
  elif i==9:
   for n in range(3):obj(-4+n*1.55,1-n*.85,[.1,.35,.75][n],1)
   for n in range(6):obj(2.6+(1.6-t)*cos(n*pi/3),(1.6-t)*sin(n*pi/3),.31,0)
  elif i==10:
   for n in range(8):obj(n-3.5,1.4-t*(.7 if n<4 else 2.8),.19 if n<4 else .38,1)
  else:
   for n in range(5):obj((n-2)*1.8*max(0,1-1.4*t),min(1,-1+5*t),.47+.34*max(0,4*t-3),1)
   if t>.85:obj(0,1,.43,0,-.8)
  s.render.filepath=str(w/f'{i}-{j}.png')
  b.ops.render.render(write_still=True)
  for o in list(s.objects):
   if o!=cam:b.data.objects.remove(o,do_unlink=True)
  if j%5==0:
   with open(w/'temp.log','a') as f:subprocess.run(['nvidia-smi','--query-gpu=temperature.gpu','--format=csv,noheader'],stdout=f)
