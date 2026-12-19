from sound import *
import difflib
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[1],device='cpu',compute_type='int8',cpu_threads=8)
segments,_=m.transcribe(str(w/'171-3D.mp4'),language='ja',beam_size=1,condition_on_previous_text=False)
r=''.join(s.text for s in segments)
(w/'asr.txt').write_text(r,'utf8')
print(difflib.SequenceMatcher(None,''.join(s for _,s,_ in a if not s.startswith('（')),r,autojunk=False).ratio())
