"""Run from repository root with blender -b -t 4 --factory-startup --python-exit-code 1 -P this_file."""
import bpy
import hashlib
import math
import pathlib
from mathutils import Vector

root = pathlib.Path(__file__).resolve().parent
models = root.parents[1] / "01_入力/素材/models"
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.fps = 30
scene.frame_end = 300
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.world = bpy.data.worlds.new("Midnight")
scene.world.color = (.005, .012, .032)
bpy.ops.object.camera_add(location=(0, 0, 22))
scene.camera = bpy.context.object
scene.camera.data.type = 'ORTHO'
scene.camera.data.ortho_scale = 18
for x in (-6, 6):
    bpy.ops.object.light_add(type='AREA', location=(x, 3, 8))
    light = bpy.context.object
    light.data.energy = 1350
    light.data.size = 6
    light.rotation_euler = (-light.location).to_track_quat('-Z','Y').to_euler()

def backbone(code, digest, x, color):
    raw = (models / (code + '.cif')).read_bytes().replace(b'\r\n', b'\n')
    assert hashlib.sha256(raw).hexdigest() == digest
    chains = {}
    for line in raw.decode().splitlines():
        row = line.split()
        if line.startswith('ATOM ') and row[3] == 'CA' and row[4] in ('.','A'):
            chains.setdefault(row[6], []).append(Vector(tuple(map(float,row[10:13]))))
    points = sum(chains.values(), [])
    center = sum(points, Vector()) / len(points)
    scale = 3.85 / max((p-center).length for p in points)
    curve = bpy.data.curves.new(code, 'CURVE')
    curve.dimensions = '3D'
    curve.bevel_depth = .073
    curve.bevel_resolution = 4
    for chain in chains.values():
        previous = None
        for p in chain:
            if previous is None or (p-previous).length > 4.5:
                spline = curve.splines.new('POLY')
            else:
                spline.points.add(1)
            spline.points[-1].co = (*((p-center)*scale), 1)
            previous = p
    obj = bpy.data.objects.new(code, curve)
    scene.collection.objects.link(obj)
    obj.location.x = x
    mat = bpy.data.materials.new(code)
    mat.diffuse_color = (*color, 1)
    curve.materials.append(mat)
    for frame, angle in ((1,0),(301,2*math.pi)):
        obj.rotation_euler.y = angle
        obj.keyframe_insert('rotation_euler', frame=frame)
    print(code, len(points), 'CA')

backbone('1HVR','88ae65ea8ab9756b408a94ab02fe922c1d80a79e6226d796f2a565aea3c0dda6',-4.3,(.04,.72,.65))
backbone('1NN2','afb7be10607089662a783993c161bc25e57ffaec98d51c011059e776c2659f46',4.3,(1,.42,.085))
scene.frame_set(1)
target = root / '第6章と第7章_主鎖比較.blend'
if target.exists():
    raise FileExistsError(target)
bpy.ops.wm.save_as_mainfile(filepath=str(target), compress=True)
