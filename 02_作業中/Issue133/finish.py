from cues import shots
from PIL import Image,ImageDraw,ImageFont
import av,bisect,functools
@functools.lru_cache(None)
def font(n):return ImageFont.truetype(r'E:\AIStudio\apps\doc_to_video\.runtime\clop63\NotoSansCJKjp-Regular.otf',n)
rows=[l.split('\t') for l in open('timing.tsv',encoding='utf8')]
titles=[l.strip() for l in open('script.md',encoding='utf8') if l.startswith('## 第')]
keys={0:'1RUZ  HA｜吸着',4:'1NN2  NA｜放出',16:'4MBS  CCR5｜マラビロク',21:'1RUZ  HA｜吸着',23:'1NN2  NA｜放出',25:'2KQT  M2｜アマンタジン',32:'3HVT  逆転写酵素',40:'3OYA  インテグラーゼ（原型泡沫状ウイルス・近縁モデル）',43:'1KI3  TK｜結合物はペンシクロビル',48:'3H98  NS5B｜RNA合成',51:'6FS6  PA｜バロキサビル酸',56:'1HVR  HIVプロテアーゼ',58:'2OC8  HCV NS3/4A',59:'1HVR  HIVプロテアーゼ',60:'2OC8  HCV NS3/4A',61:'1HVR  HIVプロテアーゼ',63:'1NN2  NA｜放出',77:'6FS6  PA｜バロキサビル酸',80:'1KI3  TK｜結合物はペンシクロビル',83:'1NN2  NA｜放出'}
table=['吸着・侵入    CCR5    マラビロク','脱殻    M2    アマンタジン','逆転写    RT    テノホビル','組み込み    IN    ドルテグラビル','複製    DNA合成    アシクロビル','成熟    HIVプロテアーゼ阻害薬','放出    NA    オセルタミビル']
a=av.open('voice.mp3');o=av.open('lesson.mp4','w');s=o.add_stream('libx264',rate=4);s.width=1920;s.height=1080;s.pix_fmt='yuv420p';s.options={'crf':'28','g':'100','bf':'0','sc_threshold':'0','preset':'veryfast'};s.thread_count=6
u=o.add_stream_from_template(a.streams.audio[0]);pack=iter(a.demux(audio=0));p=next(pack)
for k in range(1464):
 t=k/4;j=bisect.bisect_right([float(r[0]) for r in rows],t)-1
 _,c,line,_=rows[j];c=int(c)
 im=Image.new('RGB',(1920,1080),'#091c31');d=ImageDraw.Draw(im)
 mint='#55ead4';gold='#ffd26d'
 def label(x,y,z,n=40,col='white'):d.text((x,y),z,font=font(n),fill=col)
 label(85,44,'VIROLOGY    /    0'+str(c)+'     +     抗ウイルス薬',30,mint)
 if t<356:
  label(85,104,titles[c][3:],59)
  key=keys[max(i for i in keys if i<=j)]
  pic=Image.open(key[:4]+'.xyz'+str(k%48)+'.png').convert('RGBA')
  size=int(550+66*(1-__import__('math').cos(k*.130899694))/2)
  pic=pic.resize((size,size))
  im.paste(pic,(458-size//2,487-size//2),pic)
  label(70,769,key,29,gold)
  for i,z in enumerate(table):
   active=(i==[0,0,0,1,2 if j<40 else 3,4,5,6,6][c]) if c not in (1,8) else i==int(t/3)%7
   y=233+i*81
   if active:d.rounded_rectangle((930,y-6,1830,y+64),14,'#17455b')
   label(965,y,str(i+1).zfill(2),35,gold if active else mint);label(1050,y,z,37)
  for lo,hi,title,legend in shots:
   if lo<=j<hi:
    d.rounded_rectangle((900,198,1835,829),25,'#102f48')
    label(928,208,'模式図   /   '+title,32,mint)
    overlay=Image.open('motion%d.png'%k).convert('RGBA')
    im.paste(overlay,(916,285),overlay)
    label(932,744,legend,30,gold)
    if lo in (18,20,28,38,40,44,47,49,52,58,66):label(938,278,'赤  薬剤・活性体',24,'#ff8899')
  d.rectangle((0,850,1920,1080),'#051225')
  for i in range(0,len(line),39):label(78,861+62*(i//39),line[i:i+39],44)
 else:
  for i,z in enumerate(['出典・クレジット','VOICEVOX「ずんだもん」','RCSB PDB / CC0 1.0 https://creativecommons.org/publicdomain/zero/1.0/（変更: 主鎖・表面描画、着色、配置、アニメーション）','1RUZ   4MBS   1HVR   1NN2   3HVT   3OYA   6FS6   2KQT   3H98   1KI3   2OC8','Noto Sans CJK JP / Adobe・Google / SIL Open Font License 1.1 / https://openfontlicense.org/ / フォント改変なし、字形を映像へ描画','構造表示は Cα 主鎖のみ。薬との位置関係は示していません。']):label(90,160+i*125,z,27 if i in (2,4) else 42,mint if not i else 'white')
 d.rectangle((0,1072,1920*t/366,1080),mint)
 while p and p.pts!=None and p.pts*p.time_base<=t:
  p.stream=u;o.mux(p);p=next(pack,None)
 f=av.VideoFrame.from_image(im);f.pts=k;o.mux(s.encode(f))
o.mux(s.encode());o.close()
