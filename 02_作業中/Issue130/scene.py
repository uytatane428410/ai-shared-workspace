import bpy as b,numpy as np,glob,os
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.engine='BLENDER_WORKBENCH';s.render.resolution_x=s.render.resolution_y=560;s.render.film_transparent=True
s.display.shading.color_type='MATERIAL';s.display.shading.show_cavity=True
s.display.render_aa='FXAA'
b.ops.object.camera_add(location=(0,0,12));s.camera=b.context.object;s.camera.data.type='ORTHO';s.camera.data.ortho_scale=7
for file in glob.glob('*.xyz'):
 v=np.loadtxt(file);v-=v.mean(0);scale=3/np.linalg.norm(v,axis=1).max();v*=scale
 c=b.data.curves.new(file,'CURVE');c.dimensions='3D';c.bevel_depth=.072;c.bevel_resolution=2
 for j,color in enumerate([(0.03,.8,.76,1),(.12,.39,1,1),(1,.52,.1,1)]):
  m=b.data.materials.new(str(j));m.diffuse_color=color;c.materials.append(m)
 for j,a in enumerate(np.array_split(v,np.where(np.linalg.norm(np.diff(v,axis=0),axis=1)>4.5*scale)[0]+1)):
  sp=c.splines.new('POLY');sp.points.add(len(a)-1);sp.material_index=j%3
  for pt,p in zip(sp.points,a):pt.co=(*p,1)
 o=b.data.objects.new(file,c);s.collection.objects.link(o)
 for i in range(48):
  o.rotation_euler.y=i*.130899694;s.render.filepath=os.path.abspath(file+str(i)+'.png');b.ops.render.render(write_still=True)
 o.hide_render=True

