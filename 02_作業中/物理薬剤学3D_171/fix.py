from sound import *
with av.open(str(w/'171.mp4')) as src,av.open(str(w/'171-3D.mp4'),'w') as c:
 v=src.streams.video[0]
 out=c.add_stream_from_template(v)
 audio(c,'aac',np.pad((np.load(w/'x.npy')*.935).astype(np.int16),(0,12*24000)))
 for p in src.demux(v):
  if p.dts is not None:
   p.stream=out
   c.mux(p)
measure('171-3D.mp4')
