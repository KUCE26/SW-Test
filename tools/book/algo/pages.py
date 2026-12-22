"""두 책 PDF의 장 시작 쪽 → 사이트 assets/book.js, 그리고 PDF를 files/ 로 복사.  python3 pages.py videos → 설명 영상 목록만 새로"""
import json,os,re,shutil,subprocess,sys
H=os.path.dirname(os.path.abspath(__file__)); S=H+'/../../../'; out={}
def videos():   # 설명 영상 files/video-NN-이름.mp4(자료구조 · 알고리즘) · files/video-cpp-NN-이름.mp4(C++ 문법) → 장 번호와 길이 · 크기
    v={"videos":{},"cppVideos":{}}
    for f in sorted(os.listdir(S+'files')):   # 단원 쪽의 표지 그림(assets/img/poster-video-….jpg)이 없으면 12초 장면으로 만들어요
        m=re.fullmatch(r'video-(cpp-)?(\d\d)-.+\.mp4',f)
        if not m: continue
        j=S+'assets/img/poster-'+f[:-4]+'.jpg'
        if not os.path.exists(j): subprocess.run(['ffmpeg','-v','error','-y','-ss','12','-i',S+'files/'+f,'-frames:v','1','-vf','scale=960:540','-q:v','5',j],check=True)
        t=int(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',S+'files/'+f],capture_output=True,text=True).stdout))
        v['cppVideos' if m[1] else 'videos'][str(int(m[2]))]={"file":"files/"+f,"time":f"{t//60}:{t%60:02d}","size":f"{os.path.getsize(S+'files/'+f)/1048576:.1f}MB"}
    return v
if sys.argv[1:]==['videos']:   # 영상만 바뀌었을 때: 책은 그대로 두고 영상 목록만 새로
    p=S+'assets/book.js'; s=open(p).read(); k=s.index('window.SW_BOOK = ')+17; b=json.loads(s[k:].rstrip().rstrip(';')); b.update(videos()); open(p,'w').write(s[:k]+json.dumps(b,ensure_ascii=False)+';\n'); print({k:len(b[k]) for k in ('videos','cppVideos')}); sys.exit()
from pypdf import PdfReader
for key,src,name,nums in (('cpp',H+'/../cpp/out/book.pdf','cpp-basics.pdf',range(1,11)),('algo',H+'/out/book.pdf','ds-algo-concept.pdf',range(13))):
    r=PdfReader(src); d={k.lstrip('/'):r.get_destination_page_number(v)+1 for k,v in r.named_destinations.items()}
    out[key]={"file":"files/"+name,"pages":len(r.pages),"chapters":{str(i):{"page":d[f"c{i:02d}"]} for i in nums}}
    shutil.copy(src,S+'files/'+name)
out.update(videos())
open(S+'assets/book.js','w').write('/* 개념서 PDF 의 장 시작 쪽 — 책을 다시 만들면 함께 바꿔요 */\nwindow.SW_BOOK = '+json.dumps(out,ensure_ascii=False)+';\n'); print({k:out[k]['pages'] for k in ('cpp','algo')})
