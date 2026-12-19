from sound import *
from PIL import Image
sheet=Image.new('RGB',(1200,1125))
with av.open(str(w/'171-3D.mp4')) as c:
 print(c.duration,c.streams.video[0].width,c.streams.video[0].height)
 ends=np.cumsum([y for _,_,y in a])
 picks=[int(ends[max(k for k,r in enumerate(a) if r[0]==i)]*4)-5 for i in range(13)]+[1730,34]
 for k,f in enumerate(c.decode(video=0)):
  if k in picks:
   j=picks.index(k)
   sheet.paste(f.to_image().resize((400,225)),(j%3*400,j//3*225))
 print(k+1)
sheet.save(w/'sheet.jpg',quality=90)
