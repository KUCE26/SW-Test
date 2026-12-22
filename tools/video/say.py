"""문장 목록 → 음성.  say(texts) → [(sr, float32 배열)]"""
import sherpa_onnx, numpy as np, os, hashlib
H=os.path.dirname(os.path.abspath(__file__))+'/'; D=H+'sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'; C=H+'cache/'; os.makedirs(C,exist_ok=True)
_t=None
def tts():
    global _t
    if _t is None:
        m=sherpa_onnx.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin')
        c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(supertonic=m,num_threads=1)); assert c.validate(); _t=sherpa_onnx.OfflineTts(c)
    return _t
def say(text,sid=8,speed=.95):
    f=C+hashlib.md5(f'{text}|{sid}|{speed}'.encode()).hexdigest()+'.npz'
    if not os.path.exists(f):
        g=sherpa_onnx.GenerationConfig(); g.sid=sid; g.speed=speed; g.num_steps=8; g.extra={'lang':'ko'}
        a=tts().generate(text,g); x=np.array(a.samples,np.float32); th=max(.006,.02*abs(x).max()); i=np.where(abs(x)>th)[0]
        x=x[max(i[0]-int(.03*a.sample_rate),0):i[-1]+int(.15*a.sample_rate)]; np.savez(f,x=x,sr=a.sample_rate)
    z=np.load(f); return int(z['sr']),z['x']
if __name__=='__main__':
    import time; t=time.time(); sr,x=say('비에프에스는 가까운 곳부터 한 겹씩 번져 가는 탐색입니다.'); print(sr,len(x)/sr,time.time()-t)
