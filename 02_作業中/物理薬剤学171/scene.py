import bpy as b, mathutils as m,os,math
from math import sin,cos
beaker=b.data.meshes.new_from_object(b.data.objects["chemistry_set_beaker_large"].evaluated_get(b.context.evaluated_depsgraph_get()))
beaker.use_fake_user=True
s=b.context.scene
for o in list(b.data.objects):b.data.objects.remove(o,do_unlink=True)
s.render.engine='CYCLES'
p=b.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX'
p.refresh_devices()
for dev in p.devices:dev.use=dev.type=='OPTIX';print(dev.name,dev.use)
s.cycles.device='GPU'
s.render.use_persistent_data=True; s.cycles.samples=3
s.cycles.max_bounces=1
s.cycles.use_denoising=True
s.render.resolution_x=1200
s.render.resolution_y=600
s.render.resolution_percentage=100
s.world=b.data.worlds.new('studio')
s.world.use_nodes=True;s.world.node_tree.nodes.get("Background").inputs[0].default_value=(.015,.04,.08,1)
b.ops.object.camera_add(location=(0,-16,5))
cam=s.camera=b.context.object
cam.rotation_euler=(m.Vector((0,0,0))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO'
b.ops.object.light_add(type='AREA',location=(-3,-4,7))
b.context.object.data.energy=1150
b.context.object.data.size=5
mats=[]
for c in [(.05,.61,.96),(1,.42,.04),(.76,.91,1),(.05,.21,.39),(.07,.93,.65)]:
 a=b.data.materials.new('ink');a.use_nodes=True;a.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value=(*c,1);mats.append(a)
meshes=[]
for op in [b.ops.mesh.primitive_uv_sphere_add,b.ops.mesh.primitive_cube_add,b.ops.mesh.primitive_cylinder_add]:
 op();o=b.context.object;meshes.append(o.data);o.data.use_fake_user=True
 if len(meshes)==1:b.ops.object.shade_smooth()
 b.data.objects.remove(o,do_unlink=True)
beaker.materials.clear()
beaker.transform(m.Matrix.Translation(-sum(map(m.Vector,[v.co for v in beaker.vertices]),m.Vector())/len(beaker.vertices)))
meshes.append(beaker)
for mesh in meshes:mesh.materials.append(mats[0])
def obj(x,y,z,r,c=0,k=0):
 o=b.data.objects.new('part',meshes[k]);s.collection.objects.link(o)
 o.location=x,y,z;o.scale=(r,)*3 if isinstance(r,(float,int)) else r
 o.material_slots[0].link='OBJECT';o.material_slots[0].material=mats[c]
 return o
for i in range(11):
 for j in range(12):
  if os.path.exists(f"{i}_{j}.png"):continue
  for o in list(s.objects):
   if o.type=='MESH':b.data.objects.remove(o,do_unlink=True)
  t=j/11
  cam.data.ortho_scale=11
  cam.location.x=0
  if i==0:
   o=obj(-3,0,0,1,0,3);o.scale=(2.4/max(o.dimensions),)*3
   obj(-3,-1,-.45,.38,2,1)
   obj(-1,0,-.35,(.85,.85,.6),0,2);obj(1,0,0,.78,1);obj(3,0,-.2,(.83,.83,.85),2,2)
   cam.location.x=3*sin(6.28*t);cam.data.ortho_scale=11-4*sin(3.14*t)
  if i==1:
   for n in range(27):obj(-4+n%3*.58,n//9*.58,-.8+n//3%3*.58,.27,1)
   x=-2.3+3*t;obj(x,0,.6,.32,1)
   for n in range(7):obj(x+(.7+1-t)*cos(n*.9),0,.6+(.7+1-t)*sin(n*.9),.17)
   for n in range(14):obj(2.6+n%2*.7,0,n//2*.47-1.4,.23,4)
   obj(1+t*2,-.4,-.6,.3,2)
  if i==2:
   w=5-4*t
   for x,r,c in [(-4,.5,1),(-3.5+w/2,w/2,0),(.5+w/2,4-w/2,3)]:obj(x,0,0,(r,.4,1.45),c,1)
   for n in range(35):obj(-3.5+w*n/34,-.6,1.4-2.4*n/34,.075,2)
  if i==3:
   for a,h in enumerate([1,2,4]):
    for n in range(h**3):
     o=obj(0,0,0,.89/h,a,1);o.rotation_euler.z=.6*t
     v=m.Vector([((n//h**k)%h-(h-1)/2)*2.2/h for k in range(3)])
     o.location=o.rotation_euler.to_matrix()@v+m.Vector((3*a-3,0,0))
  if i in [4,5]:
   u=min(1,t*2);obj(0,0,0,.12+u*.85,1)
   for n in range(48):
    z=n/24-1;r=(1-z*z)**.5;a=n*2.4+5*t
    v=m.Vector((r*cos(a),r*sin(a),z))
    for k in range(4):
     start=m.Vector(((n%12-5.5)*.68,n//12-.9,k*.19 if i==4 else n//12*.48-1))
     pos=start.lerp(v*(1.85-k*.23),u)
     obj(*pos,.16 if not k else .084,0 if not k else 1)
    if i==5 and t>.55:obj(*(v*2.2),.42*(t-.55)*2,2)
   if i==4 and u<1:obj(0,0,-.85,(4.4,2,.7*(1-u)),3,1)
  if i in [6,10]:
   c=int(t>(.5 if i==6 else .9))
   obj(0,.6,0,(4,.32,1.7),c,1)
   u=max(0,1-1.5*t) if i==10 else 1
   for n in range(8):
    a=n*.785+1.3*t
    obj(3*u*cos(a),-.35,u*sin(a)+1-u,.42+.42*(1-u),1-c)
  if i==7:
   for x,r,h in [(-2.5,1.45,.32),(0,.86,.92)]:
    obj(x,0,-.7,(1.55,1,.11),2,1);obj(x,0,-.6+h*.57,(r,r,h),0)
   for x in [2,3.4]:obj(x,0,0,(.48,.55,1.5),2,1)
   obj(2.7,0,1.5-1.5*t,(.21,.5,.02+1.5*t),0,1)
  if i==8:
   for n in range(3):
    obj(-3+n*3,0,-1+n*.35,(1.45,1,.2+n*.35),3,1)
    obj(-3+n*3,0,-.7+n*.7+[.1,.4,.81][n],[.1,.4,.81][n],4)
   if t>.45:
    for n in range(6):obj(-2+cos(n*1.047)*(2.2-1.7*t),-.8,.9+sin(n*1.047)*(1.6-t),.27,1)
  if i==9:
   obj(0,0,-1.7,(4,1,.09),2,1)
   for n in range(3):
    for k in range(4):obj(-3.9+n*3+k*.62,0,1.45-2.7*t*((n+1)/3)**2,.1*(n+1),n)
  s.render.filepath=os.path.abspath(f'{i}_{j}.png')
  b.ops.render.render(write_still=True)
