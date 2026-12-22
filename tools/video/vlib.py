"""대본(장면 → 자막 → 화면 몇 개) → 음성 → 화면 JPEG → mp4.  자막 하나의 길이 = 음성 + 0.62초, 화면이 여러 개면 고르게 나눈다."""
import sys,os,json,subprocess,re,time
import numpy as np, cv2, soundfile as sf
from say import say
H=os.path.dirname(os.path.abspath(__file__))+'/'; FPS=30; SR=44100
def spoken(c):
    t=c['say'] or re.sub(r'[`*]','',c['cap']); return t
def stagefile():
    [os.makedirs(H+x,exist_ok=True) for x in ('frames','out')]
    fonts=''.join(f'<link rel="stylesheet" href="file://{H}../book/algo/node_modules/@fontsource/{a}/{b}.css">' for a,bs in (('noto-serif-kr',['700']),('bodoni-moda',['700','500-italic']),('jetbrains-mono',['400','700'])) for b in bs)
    import glob
    pr=[x for x in glob.glob(H+'../book/algo/node_modules/pretendard/dist/web/variable/pretendardvariable.css')]
    if pr: fonts+=f'<link rel="stylesheet" href="file://{pr[0]}">'
    open(H+'_stage.html','w').write(open(H+'stage.html').read().replace('<!--FONTS-->',fonts))
def sheet(meta,scenes,pre):
    """자막마다 마지막 화면 하나씩 작은 그림으로 모아 본다 (음성 없이)"""
    from playwright.sync_api import sync_playwright
    stagefile(); ims=[]; bad=0
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); pg=b.new_page(viewport={'width':1920,'height':1080}); pg.goto('file://'+H+'_stage.html')
        first=True
        for s in scenes:
            for c in s['caps']:
                for q,f in enumerate(c['figs']):
                    r=pg.evaluate("s=>show(s)",dict(meta,k=s['k'],h=s['h'],nh=s['nh'],notes=s['notes'],nn=c['nn'],on=c['on'],cap=c['cap'],fig=f,p=.5))
                    if first: pg.evaluate("Promise.all([...document.fonts].map(f=>f.load().catch(()=>0)))"); pg.wait_for_timeout(400); first=False
                    if r[0] or r[1] or r[2]>130 or r[3]>890: bad+=1; bad<6 and print('넘침',s['k'],q,c['cap'][:34],[r[0],r[1],r[2],round(r[3])])
                ims.append(cv2.resize(cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=88),np.uint8),1),(640,360),interpolation=cv2.INTER_AREA))
        b.close()
    k=0
    for i in range(0,len(ims),12):
        g=ims[i:i+12]; g+= [np.full((360,640,3),255,np.uint8)]*(12-len(g)); cv2.imwrite(f'{pre}_{k}.jpg',np.vstack([np.hstack(g[r:r+3]) for r in range(0,12,3)]),[1,85]); k+=1
    open(pre+'.n','w').write(str(k)); print(f'자막 {len(ims)}개, 그림 {k}장, 넘침 {bad}, 글자 {sum(len(re.sub(r"[^가-힣]","",spoken(c))) for s in scenes for c in s["caps"])}')
def build(meta,scenes,out,only=None):
    caps=[(s,c) for s in scenes for c in s['caps']]; t=0.0; states=[]; audio=[]
    for s,c in caps:
        parts=[x for x in re.split(r'(?<=[.?!])\s+',spoken(c)) if x]; w=[]
        for i,x in enumerate(parts):
            sr,a=say(x); assert sr==SR; w.append(a); w.append(np.zeros(int(.18*SR),np.float32)) if i<len(parts)-1 else None
        w=np.concatenate(w); d=max(len(w)/SR+.62,c.get('min',0),.42*len(c['figs'])); n=round(d*FPS); d=n/FPS
        audio.append((t+.1,w)); k=len(c['figs']); cut=[round(n*i/k) for i in range(k+1)]
        if k>1 and c.get('lead'): L=round(c['lead']*FPS); cut=[0]+[L+round((n-L)*i/(k-1)) for i in range(k)]
        for i,f in enumerate(c['figs']): states.append((cut[i+1]-cut[i],dict(meta,k=s['k'],h=s['h'],nh=s['nh'],notes=s['notes'],nn=c['nn'],on=c['on'],cap=c['cap'],fig=f,p=0),t+cut[i]/FPS))
        c['t']=t; t+=d
    tot=t; [st.update(p=a/tot) for _,st,a in states]
    print(f'자막 {len(caps)}개, 화면 {len(states)}개, 길이 {int(tot//60)}:{tot%60:04.1f}')
    stagefile(); fr=[]
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); pg=b.new_page(viewport={'width':1920,'height':1080}); pg.goto('file://'+H+'_stage.html')
        pg.evaluate("s=>{show(s)}",states[0][1]); pg.evaluate("Promise.all([...document.fonts].map(f=>f.load().catch(()=>0)))"); pg.wait_for_timeout(500)
        for i,(n,s,a) in enumerate(states):
            if only is not None and i not in only: fr.append(None); continue
            r=pg.evaluate("s=>show(s)",s)
            if r[0] or r[1] or r[2]>130 or r[3]>890: print('넘침',i,s['cap'][:30],r)
            f=H+f'frames/{i:03d}.jpg'; pg.screenshot(path=f,type='jpeg',quality=94); fr.append(f)
        b.close()
    if only is not None: return
    wav=np.zeros(int(tot*SR)+SR,np.float32)
    for a,w in audio: i=int(a*SR); wav[i:i+len(w)]+=w
    wav*=.89/abs(wav).max(); sf.write(H+'out/_a.wav',wav[:int(tot*SR)],SR)
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s','1920x1080','-r',str(FPS),'-i','-','-i',H+'out/_a.wav','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','128k','-movflags','+faststart',H+'out/_v.mp4'],stdin=subprocess.PIPE)
    def yuv(x):   # bt709 제한 범위
        f=x.reshape(-1,3).astype(np.float32); m=np.array([[.0722,.7152,.2126],[.5,-.38543,-.11457],[-.04585,-.45415,.5]],np.float32); y=(f@m.T).reshape(1080,1920,3)
        Y=np.clip(y[...,0]*219/255+16,0,255).round().astype(np.uint8); uv=cv2.resize(y[...,1:],(960,540),interpolation=cv2.INTER_AREA)*224/255+128; uv=np.clip(uv,0,255).round().astype(np.uint8); return Y.tobytes()+uv[...,0].tobytes()+uv[...,1].tobytes()
    prev=None; X=7
    for (n,s,a),f in zip(states,fr):
        im=cv2.imread(f); k=0
        if prev is not None:
            for k in range(1,min(X,n)): ff.stdin.write(yuv(cv2.addWeighted(im,k/X,prev,1-k/X,0)))
        z=yuv(im); [ff.stdin.write(z) for _ in range(n-k)]; prev=im
    ff.stdin.close(); assert ff.wait()==0; os.replace(H+'out/_v.mp4',out); print(out,os.path.getsize(out)//1024,'KB')
    json.dump([[round(c['t'],2),c['cap'],spoken(c)] for _,c in caps],open(out[:-4]+'.json','w'),ensure_ascii=False)
