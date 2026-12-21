import bpy as b, math as m, random as r, os
from mathutils import Vector
r.seed(231)
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=4
s.cycles.use_denoising=True
s.render.resolution_x=720
s.render.resolution_y=540
s.render.resolution_percentage=100
s.frame_end=120
s.world=b.data.worlds.new('背景')
s.world.color=(.018,.033,.064)
def group(n,parent=None):
 c=b.data.collections.new(n)
 (parent or s.collection).children.link(c)
 return c
rig=group('撮影・断面')
root=group('模式断面')
groups={}
def put(o,n,color=None):
 for c in list(o.users_collection):c.objects.unlink(o)
 if color:
  if n not in groups:groups[n]=group(n,root)
  c=groups[n]
  mat=b.data.materials.get(color)
  if not mat:
   mat=b.data.materials.new(color)
   mat.diffuse_color=(*[(int(color[i:i+2],16)/255)**2.2 for i in (0,2,4)],1)
   mat.use_nodes=True
   next(x for x in mat.node_tree.nodes if x.type=="BSDF_PRINCIPLED").inputs["Base Color"].default_value=mat.diffuse_color
  o.data.materials.append(mat)
 else:c=rig
 c.objects.link(o)
 o.name=n
 return o
def ball(n,p,d,k):
 b.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,location=p)
 o=put(b.context.object,n,k)
 o.scale=d
 for f in o.data.polygons:f.use_smooth=True
 return o
def line(n,pts,w,k):
 a=b.data.curves.new(n,'CURVE')
 a.dimensions='3D'
 a.bevel_depth=w
 a.bevel_resolution=3
 a.use_fill_caps=True
 t=a.splines.new('BEZIER')
 t.bezier_points.add(len(pts)-1)
 for v,p in zip(t.bezier_points,pts):
  v.co=p
  v.handle_left_type=v.handle_right_type='AUTO'
 return put(b.data.objects.new(n,a),n,k)
b.ops.mesh.primitive_cube_add(location=(0,-2.5,3))
cut=put(b.context.object,'断面工具')
cut.scale=(6,2.5,5)
cut.display_type='WIRE'
cut.hide_render=True
cut.hide_set(True)
for n,z,h,k in zip('皮下組織 網状層 乳頭層 基底膜 基底層 有棘層 顆粒層 角質層'.split(),[0,1.6,3.8,4.45,4.51,4.8,5.4,5.65],[1.6,2.2,.65,.06,.29,.6,.25,.35],'d69046 ca6861 e58277 893956 98476a c76583 e9928a f6bf93'.split()):
 b.ops.mesh.primitive_cube_add(location=(0,0,z+h/2))
 o=put(b.context.object,n,k)
 o.scale=(4,2,h/2)
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 a=o.modifiers.new('断面','BOOLEAN')
 a.object=cut
 a.operation='DIFFERENCE'
 a=o.modifiers.new('縁','BEVEL')
 a.width=.025
 a.segments=3
 mat=o.data.materials[0].copy()
 mat.name='透視_'+n
 mat.use_nodes=True
 sh=next(x for x in mat.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
 sh.inputs['Alpha'].default_value=.23
 mat.diffuse_color=(*mat.diffuse_color[:3],.23)
 o.data.materials.append(mat)
for j in range(3):
 for i in range(15):
  ball('脂肪細胞',(-3.7+.52*i+.09*(j%2),0,.29+.48*j+r.uniform(-.06,.06)),(.27,.24,.26),r.choice(['ffcb54','ffe587','f7aa39']))
for j in range(4):
 for i in range(22):
  ball('ケラチノサイト',(-3.8+.35*i+.12*(j%2),0,4.65+j*.24),(.17,.102,.135-.014*j),['cb7799','ef99a3','ffb0aa','ffcec2'][j])
for n,x,z,k in [('メラノサイト',-2.8,4.65,'673345'),('ランゲルハンス細胞',1.55,5.1,'43cfbe')]:
 ball(n,(x,-.16,z),(.23,.12,.16),k)
 for i in range(7):
  a=i*.87
  line(n,[(x,-.16,z),(x+.33*m.cos(a),-.18,z+.22*m.sin(a)),(x+.61*m.cos(a+.25),-.18,z+.37*m.sin(a))],.033,k)
for i in range(24):
 x=r.uniform(-4,2.9);z=r.uniform(1.8,3.8)
 line(['コラーゲン線維','エラスチン線維'][i%2],[(x+j*.17,-.035,z+.09*m.sin(j+i)) for j in range(7)],[.038,.017][i%2],['ffbeac','763e66'][i%2])
for i,k in enumerate(['b91d39','3053a5']):
 z=1.53+i*.24
 line('血管網',[(x,-.29,z+.12*m.sin(x*2)) for x in range(-4,5)],.088,k)
 for x in [-3.4,-1,.8,3.3]:
  line('血管網',[(x,-.29,z+.12*m.sin(x*2)),(x+.33*i,-.21,3),(x+.15,-.2,4.26)],.043,k)
for n,w,k,h in [('毛包',.25,'973b45',5.98),('毛幹',.105,'382337',7.25)]:
 line(n,[(-1.65,-.23,2.36),(-2,-.22,4),(-2.52,-.21,h)],w,k)
ball('毛包',(-1.65,-.22,2.32),(.32,.31,.44),'752f44')
for i in range(6):ball('皮脂腺',(-2.39+.21*m.cos(i),-.25,3.73+.28*m.sin(i)),(.19,.18,.22),'f7cd84')
line('エクリン汗腺',[(2.32+.45*m.cos(i*.4),-.24+.15*m.sin(i*.8),2.58+.38*m.sin(i*.4)+i*.008) for i in range(64)]+[(2.4+.07*m.sin(i),-.18,3.3+.15*i) for i in range(19)],.065,'83dce7')
for x,z,d,n in [(-3,4.12,.22,'マイスナー小体'),(.1,.92,.48,'パチニ小体')]:
 for i in range(6):
  f=d*(1-i*.15)
  ball(n,(x,-.36-i*.025,z),(f,.05,f*1.34),['f9dfa0','be7644'][i%2])
 line('神経終末',[(x,-.4,0),(x-.16,-.39,z*.52),(x,-.39,z)],.04,'ffe286')
for i in range(5):
 line('神経終末',[(.25,-.34,0),(.56,-.35,2.7),(.28*i-.15,-.35,3.85),(.41*i-.5,-.35,4.78+.16*m.sin(i))],.029,'ffe278')
for p,power,size in [((-4,-6,9),650,6),((5,-4,4),330,5),((0,4,9),800,4)]:
 b.ops.object.light_add(type='AREA',location=p)
 o=put(b.context.object,'照明')
 o.data.energy=power
 o.data.size=size
 o.rotation_euler=(Vector((0,0,3))-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add()
o=s.camera=put(b.context.object,'内部移動')
for frame,x,y,z,t in [(1,4,-16,9,3.5),(28,0,-5,6.55,5.84),(50,0,-5,5.3,5),(83,0,-7,3.6,3.1),(120,0,-6,1.4,1.15)]:
 o.location=(x,y,z)
 o.rotation_euler=(Vector((0,0,t))-o.location).to_track_quat('-Z','Y').to_euler()
 for attr in ['location','rotation_euler']:o.keyframe_insert(attr,frame=frame)
s.frame_set(1)
credit=b.data.texts.new('CREDITS')
credit.write('Issue #231 / Codex / 全部品は新規の模式表現。縮尺・密度・位置は説明用。外部素材使用なし。HRA外形・実分子未収録。')
def save(suffix):
 path=os.path.abspath('デフォルトモデル_皮膚'+suffix+'.blend')
 assert not os.path.exists(path)
 print('PARTS',len(s.objects)-5)
 b.ops.wm.save_as_mainfile(filepath=path,compress=True)
save('')
root=group('分子位置のみ・実構造なし')
for id,x,z in zip('3TNU 9K3P 3KQG 5NAY 1CAG 8GFA 3J9P 3RZE 7YFD 8E9Z 1M17'.split(),[-.3,-2.6,1.55,.1,-.65,-.5,1.14,-1,1.42,2.32,.52],[5.13,4.65,5.1,4.48,3.1,4.78,4.66,3.1,5.21,2.58,4.89]):
 ball(id+' 模式位置',(x,-.44,z),(.081,)*3,'68ff93')
credit.write(' 緑球はPDB ID別の投影位置目印のみ。')
save('_分子位置模式')
