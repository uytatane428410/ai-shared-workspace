import io, json, re, wave
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.parse import quote

root = Path(__file__).parent
terms = dict(pair.split('=') for pair in """
脱殻=ダッカク DNA鎖=ディーエヌエーサ 鎖=クサリ 3D=スリーディー HIV=エイチアイブイ
CD4=シーディーフォー CCR5=シーシーアールファイブ M2=エムツー RNA=アールエヌエー
DNA=ディーエヌエー mRNA=メッセンジャーアールエヌエー A型=エーガタ
NS3/4A=エヌエススリー、フォーエー NS5A=エヌエスファイブエー NS5B=エヌエスファイブビー
C型=シーガタ B型=ビーガタ 48時間=ヨンジュウハチジカン 国試=コクシ
""".split())

def post(path, data=b''):
    with urlopen(Request('http://127.0.0.1:50021/'+path,data,{'Content-Type':'application/json'}),timeout=30) as r:
        return r.read()

def stamp(samples):
    sec, ms = divmod(round(samples/24),1000)
    return f'{sec//3600:02}:{sec//60%60:02}:{sec%60:02},{ms:03}'

chapters = re.findall(r'^## 第(\d)章.*\n.+\n\n(.+)',(root/'台本.md').read_text(encoding='utf8'),re.M)
assert len(chapters)==9
clock = 0
subs = []
rows = ['章\t開始\t原文\t読み']
for chapter, script in chapters:
    for line in re.split(r'(?<=[。？])|(?<=（4秒の間）)',script):
        if not line:
            continue
        if line=='（4秒の間）':
            rows.append(f'{chapter}\t{stamp(clock)}\t{line}\t無音')
            clock+=96000
            continue
        spoken = re.sub('|'.join(sorted(terms,key=len,reverse=True)),lambda m:terms[m[0]],line)
        query=json.loads(post('audio_query?speaker=3&text='+quote(spoken)))
        query['speedScale']=1.5
        rows.append(f"{chapter}\t{stamp(clock)}\t{line}\t{query['kana']}")
        with wave.open(io.BytesIO(post('synthesis?speaker=3',json.dumps(query).encode()))) as w:
            assert w.getframerate()==24000
            end=clock+w.getnframes()
        subs.append(f'{len(subs)+1}\n{stamp(clock)} --> {stamp(end)}\n{line}\n\n')
        clock=end
for name,data in [('字幕案.srt',''.join(subs)),('読み確認.tsv','\n'.join(rows)+'\n')]:
    with (root/name).open('x',encoding='utf8',newline='\n') as out:
        out.write(data)
print(len(subs),stamp(clock))
