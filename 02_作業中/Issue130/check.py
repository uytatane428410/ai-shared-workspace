import whisper,av,numpy as np,torch
print(torch.cuda.is_available(),flush=True)
model=whisper.load_model(r'E:\AIStudio\apps\Whisper\models\large-v3-turbo.pt')
x=np.concatenate([f.to_ndarray()[0] for f in av.open('voice.mp3').decode(audio=0)])
y=np.interp(np.arange(0,len(x)-1,1.5),np.arange(len(x)),x).astype('float32')
open('asr.txt','w',encoding='utf8').write(model.transcribe(y,language='ja')['text'])
