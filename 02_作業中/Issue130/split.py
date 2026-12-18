import av,os
a=av.open('lesson.mp4')
out=[]
for i in range(3):
 o=av.open(f'part{i+1}.mp4','w');out.append((o,[o.add_stream_from_template(s) for s in a.streams]))
for p in a.demux():
 if p.pts is None:continue
 i=max(0,int(p.pts*p.time_base//125));o,streams=out[i]
 off=int(i*125/p.time_base);p.pts-=off;p.dts-=off;p.stream=streams[p.stream.index];o.mux(p)
for o,_ in out:o.close()
for i in range(3):
 name=f'part{i+1}.mp4'
 print(name,os.stat(name).st_size,sum(1 for f in av.open(name).decode(video=0)),sum(f.samples for f in av.open(name).decode(audio=0)))
