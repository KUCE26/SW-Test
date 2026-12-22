"""합성한 문장을 음성 인식으로 되받아 적어 원문과 견준다"""
import sys,re,glob,difflib; import os; H=os.path.dirname(os.path.abspath(__file__))+'/'
import sherpa_onnx,numpy as np; from say import say; import importlib; from vlib import spoken
d=glob.glob(H+'asr/*/')[0]; R=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=d+'model.int8.onnx',tokens=d+'tokens.txt',language='ko',use_itn=False,num_threads=2)
m=importlib.import_module(sys.argv[1]); n=lambda s:re.sub(r'[^가-힣a-z0-9]','',s.lower())
import vk
for s in vk.S:
    for c in s['caps']:
        for x in [x for x in re.split(r'(?<=[.?!])\s+',spoken(c)) if x]:
            sr,a=say(x); st=R.create_stream(); st.accept_waveform(sr,a); R.decode_stream(st); h=st.result.text; r=difflib.SequenceMatcher(None,n(x),n(h)).ratio(); k=(len(a)/sr-.18)/max(1,len(n(x)))
            if r<.8 or not .11<k<.27: print(f'{r:.2f} {k:.3f}\n  원문 {x}\n  들림 {h}')
