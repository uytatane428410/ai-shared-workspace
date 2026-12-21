from pathlib import Path
output=Path(__file__).resolve().with_name('skin.blend')
if output.exists(): raise FileExistsError(output)
import bpy as b, math as m, random
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=5
s.cycles.use_denoising=True
s.render.resolution_x=640
s.render.resolution_y=480
s.render.resolution_percentage=100
s.frame_end=120
s.world=b.data.worlds.new('Studio')
s.world.color=(.12,.15,.21)
random.seed(231)
def group(n):
 global g
 g=b.data.collections.new(n)
 s.collection.children.link(g)
def link(o,n):
 for c in list(o.users_collection):c.objects.unlink(o)
 g.objects.link(o)
 o.name=n
 return o
def mat(o,h,a=1):
 k=h+str(a)
 t=b.data.materials.get(k)
 if not t:
  t=b.data.materials.new(k)
  t.use_nodes=True
  t.diffuse_color=(*[int(h[i:i+2],16)/255 for i in (0,2,4)],a)
  p=t.node_tree.nodes.get('Principled BSDF')
  p.inputs['Base Color'].default_value=t.diffuse_color
  p.inputs['Alpha'].default_value=a
 o.data.materials.append(t)
 return o
def ball(n,x,z,r,h,y=0):
 b.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,location=(x,y,z))
 o=link(b.context.object,n)
 o.scale=(r,r,r) if type(r)!=tuple else r
 b.ops.object.shade_smooth()
 return mat(o,h)
def tube(n,pts,r,h,y=0):
 d=b.data.curves.new(n,'CURVE')
 d.dimensions='3D'
 d.bevel_depth=r
 d.bevel_resolution=3
 p=d.splines.new('BEZIER')
 p.bezier_points.add(len(pts)-1)
 for v,(x,z) in zip(p.bezier_points,pts):
  v.co=(x,y,z)
  v.handle_left_type=v.handle_right_type='AUTO'
 return mat(link(b.data.objects.new(n,d),n),h)
group('断面操作')
b.ops.mesh.primitive_cube_add(location=(0,-2,3))
cut=link(b.context.object,'断面 Y移動')
cut.scale=(5,1.55,5)
cut.display_type='WIRE'
cut.hide_render=True
cut.hide_set(True)
def layer(n,z,u,h):
 b.ops.mesh.primitive_cube_add(location=(0,0,(z+u)/2))
 o=link(b.context.object,n)
 o.dimensions=(8,3,u-z)
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 q=o.modifiers.new('断面','BOOLEAN')
 q.object=cut
 q.operation='DIFFERENCE'
 q=o.modifiers.new('縁','BEVEL')
 q.width=.025
 q.segments=3
 mat(o,h,.27)
gold='ffac21'
pink='e56865'
cyan='16beb5'
purple='7137be'
group('皮下組織')
layer('皮下組織',0,1.55,'fcba42')
for i in range(14):
 for j in range(3):
  ball('脂肪細胞',-3.74+i*.57,.27+j*.49,(.275,.25,.24),random.choice([gold,'fcdc58','ff8e24']),random.uniform(.05,.4))
group('真皮')
layer('網状層',1.55,4,'d45249')
layer('乳頭層',4,4.5,'ff8969')
for i in range(11):
 tube(['コラーゲン線維','エラスチン線維'][i%2],[(j*.48-3.85,1.75+i*.23+.12*m.sin(j+i)) for j in range(17)],.034 if i%2==0 else .017,['ffbf93','ab5069'][i%2],.55)
for n,x,z in [('線維芽細胞',-1,3.55),('肥満細胞',.5,2.4),('マクロファージ',-3.3,2.7),('T細胞',1.35,3.4),('好酸球',-.6,2.65)]:
 ball(n,x,z,(.36 if x==-1 else .21,.18,.16),purple,-.12)
 ball(n+' 核',x,z,.09,'241057',-.28)
group('表皮')
for n,z,u,h in [('基底層',4.5,4.85,'ab425e'),('有棘層',4.85,5.35,pink),('顆粒層',5.35,5.65,'f68d58'),('角質層',5.65,6,'ffd689')]:layer(n,z,u,h)
tube('基底膜',[(i*.25-4,4.5+.055*m.sin(i)) for i in range(33)],.04,'ffc852',-.25)
for i in range(16):
 for j in range(4):
  x=i*.49-3.68
  z=4.68+j*.27
  ball('ケラチノサイト',x,z,(.24,.18,.13),['d8506a','e87468','fd9466','ffb568'][j],.1)
  ball('核',x,z,.075,'783156',-.055)
for n,x,z,h in [('メラノサイト',-1.4,4.68,'522014'),('ランゲルハンス細胞',1.5,5.1,cyan),('メルケル細胞',3,4.67,purple)]:
 ball(n,x,z,.17,h,-.28)
 if x!=3:
  for i in [-1,1]:tube(n+' 突起',[(x,z),(x+i*.3,z+.2),(x+i*.58,z+.16)],.038,h,-.29)
for i,n in enumerate('フィラグリン メラニン チロシナーゼ セラミド NMF デスモソーム タイトジャンクション'.split()):
 ball(n,[-3,-1.55,-1.3,2,2.4,-2.46,.49][i],[5.48,4.95,4.7,5.85,5.81,5.2,5.48][i],.062,'562b16' if i in [1,2] else cyan,-.37)
group('付属器')
for n,r,h in [('毛包',.25,'ab4550'),('毛幹',.106,'28120e')]:
 tube(n,[(-2,2.3),(-2.32,4),(-2.7,6)]+([(-3.12,7.2)] if r<.2 else []),r,h,-.15 if r>.2 else -.38)
ball('毛乳頭細胞',-2,2.25,.19,pink,-.34)
tube('立毛筋',[(-2.2,3.1),(-3.6,4.45)],.084,'bc2121')
for i in range(6):ball('皮脂腺・皮脂腺細胞',-2+.2*(i%2),3.7+i*.09,.16,gold,-.2)
tube('エクリン汗腺 導管',[(2.55,2.6),(2.4,4),(2.48,5.6),(2.42,6)],.075,cyan)
tube('汗腺 分泌部',[(2.55+.46*m.sin(i*.35),2.1+i*.023+.23*m.cos(i*.35)) for i in range(45)],.076,cyan,-.16)
for i,n in enumerate(['爪床','爪','爪母']):
 ball('別図 '+n,3.25 if i<2 else 2.67,6.42+i*.13,(.64 if i<2 else .16,.22,.1),[pink,'ffeacd',purple][i])
group('血管・神経')
for i,h in enumerate(['ce1018','164dc0','30bf74']):
 z=1.53+i*.2
 tube(['動脈','静脈','リンパ管'][i],[(-4,z),(0,z+.08),(4,z)],.072,h,-.25)
 for x in [-3.6,-.2,1.8,3.5]:
  x+=i*.11
  tube('毛細血管網' if i<2 else 'リンパ分枝',[(x,z),(x-.13,3),(x,4.3-i*.1),(x+.13,3.9)],.032,h)
tube('感覚神経終末',[(0,.4),(.8,2),(.55,4),(.8,5.18)],.048,gold,-.21)
for n,x,z in [('パチニ小体',-1,.92),('マイスナー小体',-.8,4.23),('メルケル神経',3,4.5)]:
 tube(n+' 分枝',[(.8,2),(x,z)],.044,gold,-.22)
 for i in range(4):
  r=(.39 if z<1 else .15)-i*(.08 if z<1 else .03)
  ball(n,x,z,(r,.08,r*1.42),[gold,'fff298'][i%2],-.24-i*.055)
group('受容体（作用点）全て模式')
def targets(x,z,names):
 a=names.split()
 for i,n in enumerate(a):
  ball(n,x+(i%4-min(3,len(a)-1)/2)*.085,z+i//4*.085,.039,'04ffff' if i%2 else 'ff14bf',-.52)
targets(-.74,5.22,'GR_1M2Z_LBD VDR_1DB1_LBD RARγ_2LBD_LBD')
for x,z in [(-.24,4.9),(1.35,3.26)]:
 targets(x,z,'JAK2_6VGL_JH1 1TCO_ウシ近縁FKBP12タクロリムス 5C1V_ヒト触媒 PDE4B_4MYQ_部分 PDE4D_3G4G_部分')
 targets(x,z+.29,'IL4Rα_3BPO_細胞外 TSLP_5J11')
targets(-.74,5.36,'EGFR_1M17 PAR2_9D0A IL17A_4HR9 複合体_7ZAN')
targets(.8,5.13,'TRPV1_8GFA TRPV1_8GF9 TRPA1_3J9P NK1R_7RMH PAR2_9D0A')
targets(.5,2.43,'H4_7YFD NK1R_7RMH')
targets(1.32,3.7,'IL23_3D87_p19 IL23_3D87_p40')
targets(-.22,2.2,'H1_3RZE TNF_1TNF_可溶性三量体')
targets(-2,2.2,'SRD5A2_7BW1 AR_1T7T')
targets(-1.85,4,'SRD5A2_7BW1 AR_1Z95')
for x,z,n in [(-1.24,4.68,'MC1R_9K3P'),(1.5,5.1,'langerin_3KQG'),(2.5,2.4,'M3_8E9Z'),(0,4.5,'IV型NC1_5NAY'),(-1,3,'三重らせん_1CAG'),(1,5.8,'βdefensin3_1KJ6'),(-3.18,5.2,'K5_14_3TNU')]:targets(x,z,n)
group('撮影')
for x,y,z,w in [(-4,-6,10,760),(5,-4,5,410),(1,4,8,660)]:
 b.ops.object.light_add(type='AREA',location=(x,y,z))
 o=link(b.context.object,'Area')
 o.data.energy=w
 o.data.size=5
 o.rotation_euler=(Vector((0,0,3))-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add()
o=s.camera=link(b.context.object,'断面移動')
o.data.lens=39
for f,y,z,t in [(1,-12,8,3.5),(30,-3,6.4,5.8),(60,-2.8,5.2,5),(90,-3.7,3.4,3),(120,-4,1.15,1)]:
 o.location=(0,y,z)
 o.rotation_euler=Vector((0,-y,t-z)).to_track_quat('-Z','Y').to_euler()
 for k in ['location','rotation_euler']:o.keyframe_insert(k,frame=f)
s.frame_set(1)
b.data.texts.new('Credits').write('Codex #231 自作模式図。全層・細胞・付属器・線維・分子・作用点は模式。爪は別図。縮尺・分布は説明用。HRA・PDB原本未使用。IDは差替候補。')
print('PARTS',sum(o.type in ['MESH','CURVE'] for o in s.objects)-1)
b.ops.wm.save_as_mainfile(filepath=str(output),compress=True)
