import bpy as b,glob,subprocess
for i,path in enumerate(sorted(glob.glob('*.blend'),key=len)):
 b.ops.wm.open_mainfile(filepath=path)
 s=b.context.scene
 for f in (1,60,120):
  s.frame_set(f)
  s.render.filepath='//%d_%d.png'%(i,f)
  b.ops.render.render(write_still=True)
  print('TEMP',subprocess.check_output(['nvidia-smi','--query-gpu=temperature.gpu','--format=csv,noheader']).strip())
