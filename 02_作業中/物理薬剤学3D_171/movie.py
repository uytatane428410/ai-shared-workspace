from sound import *
from PIL import Image,ImageDraw,ImageFont
from functools import cache
@cache
def font(n):return ImageFont.truetype(r'E:\AIStudio\apps\doc_to_video\.runtime\clop63\NotoSansCJKjp-Regular.otf',n)
titles=['溶解から分散まで','４つの資料','結晶と水和 ｜ 脂質膜','拡散層と濃度勾配','粒度と表面積','界面吸着とミセル','クラフト点と曇点','HLB と乳剤の型','接触角と細孔','分散系の大きさと凝析','懸濁粒子の沈降','乳滴の合一と転相','復習クイズ']
labels=['固体　　水面　　油滴　　分散液','資料 7 ／ 9 ／ 10 ／ 12・13','赤＝イオン形　 白＝非イオン形　 緑＝脂質膜','飽和層　　　拡散層 δ　　　均一層','角砂糖　　　　グラニュー糖　　　　粉糖','青＝親水基　 緑＝親油基　 黄＝油','イオン性の会合　／　非イオン性の白濁','青＝水　 黄＝油','傘　　　　　　ガラス　　　　　錠剤の細孔','分子　／　コロイド　／　粗大粒子　　　　　凝析','小粒子　　　　　　　　　　大粒子','黄＝油　 青＝水','① 弱塩基と pH　② 攪拌　③ CMC　④ HLB 5　⑤ ぬれ　⑥ 電解質']
ends=np.cumsum([y for _,_,y in a])
credits=(w/'text.md').read_text('utf8').split('## クレジット・使用台帳 #171')[1].strip().splitlines()
def frame(k):
 time=k/4
 n=ends.searchsorted(time,side='right')
 im=Image.new('RGB',(1920,1080),'#0b1b30')
 d=ImageDraw.Draw(im)
 def put(x,y,s,size=40,c='white',anchor='lm'):d.text((x,y),s,font=font(size),fill=c,anchor=anchor)
 mint='#5be2cf'
 if n==len(a):
  put(100,90,'制作素材と利用条件',54,mint)
  y=210
  for line in credits:
   for l in [line[i:i+54] for i in range(0,len(line),54)]:
    put(100,y,l,30)
    y+=58
   y+=42
  return im
 i,x,dur=a[n]
 start=ends[n]-dur
 pause=x.startswith('（')
 if pause:x=a[n-1][1]
 part=[m for m,r in enumerate(a) if r[0]==i]
 u=(time-(ends[part[0]]-a[part[0]][2]))/sum(a[m][2] for m in part)
 put(95,70,f'{i:02}   /   物理薬剤学',34,mint)
 put(500,70,titles[i],49)
 put(1820,70,'3D 模式図   •   縮尺任意',30,mint,'rm')
 d.line((95,132,1825,132),'#39516a',2)
 if i<12:
  j=min(20,int(21*u))
  pic=Image.open(w/f'{max(i,1)}-{j}.png').convert('RGBA')
  im.paste(pic,(240,140),pic)
  label=labels[i]
  if i==7:label+=('　 O/W ・ マヨネーズ' if j<10 else '　 W/O ・ バター')
  put(960,780,label,36,mint,'mm')
 else:
  for h,l in enumerate(['弱塩基と pH','攪拌と溶解速度','CMC と表面張力','HLB 5 の用途','錠剤崩壊とぬれ','疎水コロイドと電解質']):
   put(195+h%2*820,280+h//2*175,str(h+1)+'    '+l,48,mint)
 d.rectangle((0,840,1920,1080),'#132c45')
 if pause:put(95,800,f'想起   {int(ends[n]-time+.999)}',34,'#ffbe57')
 lines=[x[h:h+34] for h in range(0,len(x),34)]
 for h,l in enumerate(lines):put(960,933+(h-(len(lines)-1)/2)*60,l,48,'white','mm')
 put(96,1040,'出典　'+['Issue #171','Issue #171','7.pdf','7.pdf','7.pdf','9.pdf','9.pdf','10_.pdf.pdf','10_.pdf.pdf','12_13_.pdf.pdf','12_13_.pdf.pdf','12_13_.pdf.pdf','資料 7・9・10・12/13'][i]+'   ／   Issue #171 台本より',25,mint)
 put(1820,1040,'VOICEVOX：ずんだもん',25,mint,'rm')
 d.rectangle((0,1072,int(time/ends[-1]*1920),1080),mint)
 return im
with av.open(str(w/'171.mp4'),'w') as c:
 st=c.add_stream('h264_nvenc',rate=4)
 st.width,st.height=1920,1080
 st.pix_fmt='yuv420p'
 st.bit_rate=2500000
 audio(c,'aac',np.pad(np.load(w/'x.npy'),(0,12*24000)))
 for k in range(round((ends[-1]+12)*4)):
  if k%100==0:
   import subprocess
   with open(w/'temp.log','a') as f:subprocess.run(['nvidia-smi','--query-gpu=temperature.gpu','--format=csv,noheader'],stdout=f)
  f=av.VideoFrame.from_image(frame(k))
  f.pts=k
  for p in st.encode(f):c.mux(p)
 for p in st.encode():c.mux(p)
measure('171.mp4')
