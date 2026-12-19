import av,numpy as np,json,textwrap,bisect,os
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
rows=json.load(open("rows.json"))
times=np.cumsum([0]+[r[2]/24000 for r in rows])
titles="物理薬剤学 四つの資料 溶解とイオン化 拡散層と濃度勾配 粒子径と表面積 界面とミセル クラフト点と曇点 HLBと乳剤の型 接触角とぬれ コロイド 懸濁剤の沈降 乳剤の分離 復習クイズ".split()
notes=["固体　／　水面　／　油滴　／　分散液","溶解　　界面　　ぬれ　　分散","水和するイオン形と脂質膜に入りやすい非イオン形（単純拡散）","飽和層　｜　拡散層 δ　｜　均一層　　　　濃度勾配の大きさ (Cs − C) / δ","角砂糖　　　グラニュー糖　　　粉糖　　　　dC/dt = DS(Cs − C) / (δV)","青は親水基、橙は親油基と油　　CMC付近で表面張力の傾きが変化","イオン性の結晶 → ミセル　／　一部の非イオン性では加温で白濁","O/W　マヨネーズ　　W/O　バター　　　水は青、油は橙","小さい接触角　　　大きい接触角　　　細孔への浸入","分子 < 1 nm　　　コロイド 1〜1000 nm　　　粗大 > 1000 nm","半径が大きいほど速く沈む　　同じ密度差・粘度で比較","浮上　→　凝集　→　合一　／　転相の74%は教材上の目安","資料を閉じて、六つの答えを思い出そう"]
@lru_cache(None)
def font(n):return ImageFont.truetype("NotoSansCJKjp-Regular.otf",n)
@lru_cache(15)
def pic(i,j):
 import time
 for attempt in range(180):
  try:return Image.open(f"{i}_{j}.png").convert("RGB")
  except OSError:time.sleep(1)
 raise RuntimeError((i,j))
def draw(sec):
 im=Image.new("RGB",(1920,1080),"#081c31");d=ImageDraw.Draw(im)
 def txt(x,y,v,n=42,c="white",a="mm"):
  while d.textlength(v,font=font(n))>1770:n-=1
  d.text((x,y),v,font=font(n),fill=c,anchor=a)
 mint="#68e2cf"
 if sec>=times[-1]:
  txt(100,125,"制作素材とクレジット",60,mint,"lm")
  y=270
  for line in open("台本.md",encoding="utf8").read().splitlines()[-5:]:
   for part in textwrap.wrap(line,75,break_on_hyphens=False):
    txt(100,y,part,35,"white","lm");y+=59
   y+=27
  return im
 n=bisect.bisect_right(times,sec)-1
 i,v,_=rows[n];pause=v.startswith("（")
 start=next(k for k,r in enumerate(rows) if r[0]==i)
 ans=next(k for k,r in enumerate(rows) if r[0]==i and r[1].startswith("（")) if i else -1
 scene=max(0,i-1)
 txt(80,75,f"{i+1:02}   /   {titles[i]}",53,"white","lm")
 txt(1830,75,"物理薬剤学   •   3D 模式表現",32,mint,"rm")
 if i==12:
  for k,q in enumerate(["弱塩基性薬物の溶解度と pH 低下","攪拌で溶解が速くなる理由","CMC 超での表面張力","HLB 5 の用途","錠剤の崩壊に関わるぬれ","疎水コロイドに電解質を添加"]):
   txt(285,220+84*k,f"0{k+1}     {q}",47,mint if n==ans+2+k else "white","lm")
 else:
  j=min(11,int((sec-times[start])*.45)) if not i else (int((sec-times[start])*.6)%3 if n<=ans else int((sec-times[ans+1])*2)%12)
  im.paste(pic(scene,j),(360,130))
 if i==7 and n>ans:notes[i]="O/W　マヨネーズ" if j<6 else "W/O　バター"
 if i==7 and n>ans:notes[i]+="　　　水は青、油は橙"
 txt(960,765,("考える時間　　残り "+str(int(np.ceil(times[n+1]-sec)))+" 秒") if pause else notes[i] if n>ans else "問いを聞いて思い出そう",38,mint)
 d.rounded_rectangle((65,815,1855,993),22,"#143553")
 cap=rows[n-1][1] if pause else v
 lines=textwrap.wrap(cap,34)
 for k,line in enumerate(lines):txt(960,905+57*(k-(len(lines)-1)/2),line,49)
 txt(80,1033,"VOICEVOX：ずんだもん",26,mint,"lm")
 txt(1840,1033,"出典　"+("資料 7・9・10・12/13" if i in (0,1,12) else ["7.pdf","9.pdf","10_.pdf.pdf","12_13_.pdf.pdf"][sum(i>=k for k in [5,7,9])]),26,"white","rm")
 return im
with av.open("final.m4a") as a,av.open("study.mp4","w") as c:
 st=c.add_stream("libx264",rate=4);st.width=1920;st.height=1080;st.pix_fmt="yuv420p";st.options={"crf":"19","preset":"veryfast"}
 au=c.add_stream_from_template(a.streams.audio[0])
 for k in range(int(times[-1]*4)+49):
  f=av.VideoFrame.from_image(draw(k/4));f.pts=k;c.mux(st.encode(f))
 c.mux(st.encode())
 for packet in a.demux(audio=0):
  if packet.dts is not None:packet.stream=au;c.mux(packet)
