"""두 책 PDF의 장 시작 쪽 → 사이트 assets/book.js, 그리고 PDF를 files/ 로 복사"""
import json,os,shutil
from pypdf import PdfReader
H=os.path.dirname(os.path.abspath(__file__)); S=H+'/../../../'; out={}
for key,src,name,nums in (('cpp',H+'/../cpp/out/book.pdf','cpp-basics.pdf',range(1,11)),('algo',H+'/out/book.pdf','ds-algo-concept.pdf',range(13))):
    r=PdfReader(src); d={k.lstrip('/'):r.get_destination_page_number(v)+1 for k,v in r.named_destinations.items()}
    out[key]={"file":"files/"+name,"pages":len(r.pages),"chapters":{str(i):{"page":d[f"c{i:02d}"]} for i in nums}}
    shutil.copy(src,S+'files/'+name)
out['videos']={"6":{"file":"files/video-06-bfs.mp4","time":"3분 39초"}}   # 단원 번호 → 설명 영상
open(S+'assets/book.js','w').write('/* 개념서 PDF 의 장 시작 쪽 — 책을 다시 만들면 함께 바꿔요 */\nwindow.SW_BOOK = '+json.dumps(out,ensure_ascii=False)+';\n'); print({k:out[k]['pages'] for k in ('cpp','algo')})
