"""두 책 PDF의 장 시작 쪽 → 사이트 assets/book.js, 그리고 PDF를 files/ 로 복사"""
import json,os,shutil,subprocess
from pypdf import PdfReader
H=os.path.dirname(os.path.abspath(__file__)); S=H+'/../../../'; out={}
for key,src,name,nums in (('cpp',H+'/../cpp/out/book.pdf','cpp-basics.pdf',range(1,11)),('algo',H+'/out/book.pdf','ds-algo-concept.pdf',range(13))):
    r=PdfReader(src); d={k.lstrip('/'):r.get_destination_page_number(v)+1 for k,v in r.named_destinations.items()}
    out[key]={"file":"files/"+name,"pages":len(r.pages),"chapters":{str(i):{"page":d[f"c{i:02d}"]} for i in nums}}
    shutil.copy(src,S+'files/'+name)
for f in sorted(os.listdir(S+'files')):   # 설명 영상 files/video-NN-이름.mp4 → 단원 번호와 길이
    if f.startswith('video-'):
        t=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',S+'files/'+f],capture_output=True,text=True).stdout))
        out.setdefault('videos',{})[str(int(f[6:8]))]={"file":"files/"+f,"time":f"{t//60}분 {t%60}초"}
open(S+'assets/book.js','w').write('/* 개념서 PDF 의 장 시작 쪽 — 책을 다시 만들면 함께 바꿔요 */\nwindow.SW_BOOK = '+json.dumps(out,ensure_ascii=False)+';\n'); print({k:out[k]['pages'] for k in ('cpp','algo')})
