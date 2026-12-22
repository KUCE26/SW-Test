"""영상 대본 도구: 장면 · 자막 · 그림 만들기와 읽기용 글(숫자 · 코드 이름 → 한글 발음).
자막에서 숫자는 값(일, 이, 삼)으로 읽힌다. 개수는 자막에 「세 개」처럼 한글로 적는다."""
import re,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import vlib
S=[]
def scene(k,h,nh,notes): S.append(dict(k=k,h=h,nh=nh,notes=notes,caps=[]))
def cap(c,figs,nn,on=None,say=None,**k):
    if figs and isinstance(figs[0],dict): figs=[figs]
    S[-1]['caps'].append(dict(cap=c,figs=figs,nn=nn,on=nn-1 if on is None else on,say=read(say or c),**k))
def G(v,m=None,s=92,idx=False,cp=None): return dict(t='grid',v=[[str(x) for x in r] for r in v],m=m or {},s=s,idx=idx,cap=cp)
def A(v,m=None,ptr=None,s=76,lab=None,cp=None,**k): return dict(t='arr',v=[str(x) for x in v],m={str(a):b for a,b in (m or {}).items()},ptr=ptr,s=s,lab=lab,cap=cp,**k)
def ST(v,m=None,lab='스택',**k): return dict(t='stk',v=[str(x) for x in v],m={str(a):b for a,b in (m or {}).items()},lab=lab,**k)
def Q(v,out='',n=(),lab='큐'): return dict(t='q',v=[str(x) for x in v],out=str(out),n=list(n),lab=lab)
def V(*v): return dict(t='vars',v=[list(x) for x in v])
def TB(h,v,on=None): return dict(t='table',h=h,v=v,on=on)
def FL(v,m=None): return dict(t='flow',v=v,m={str(a):b for a,b in (m or {}).items()})
def TX(v,s=27): return dict(t='txt',v=v,s=s)
def BIG(*v): return dict(t='big',v=list(v))
def R(*v,g=80): return dict(t='row',v=list(v),g=g)
def GR(n,e,w,h,dir=False,**k): return dict(t='gr',n=n,e=e,w=w,h=h,dir=dir,**k)
def IV(v,mx,step=1,w=1000): return dict(t='iv',v=v,max=mx,step=step,w=w)
def code(src,s=24):
    L=src if isinstance(src,list) else src.strip('\n').split('\n')
    return lambda *on:[dict(t='code',v=L,on=list(on),s=s)]
def PS(src,s=31):
    L=[l for l in src.strip('\n').split('\n')]
    return lambda *on:[dict(t='ps',v=L,on=list(on),s=s)]
def book(ch,file,name):
    t=open(vlib.H+f'../book/algo/code/ch{ch:02d}/{file}.cpp').read(); return t.split(f'//[{name}\n')[1].split('//]')[0].rstrip('\n').split('\n')
D='영 일 이 삼 사 오 육 칠 팔 구'.split()
def num(n):
    n=int(n)
    if n<10: return D[n]
    r='';big=['','만','억','조'];g=[]
    while n: g.append(n%10000); n//=10000
    for i in range(len(g)-1,-1,-1):
        x=g[i]
        if not x: continue
        p=''
        for u,w in ((1000,'천'),(100,'백'),(10,'십')):
            if x//u: p+=('' if x//u==1 else D[x//u])+w; x%=u
        if x: p+=D[x]
        if i==1 and p=='일' and len(g)==2: p=''
        r+=p+big[i]+(' ' if i else '')
    return r.strip()
L=dict(zip('abcdefghijklmnopqrstuvwxyz','에이 비 씨 디 이 에프 지 에이치 아이 제이 케이 엘 엠 엔 오 피 큐 알 에스 티 유 브이 더블유 엑스 와이 제트'.split()))
W={'bfs':'비 에프 에스','dfs':'디 에프 에스','dp':'디 피','stl':'에스 티 엘','c++':'씨 플러스플러스','int':'인트','long':'롱','dr':'디 알','dc':'디 씨','nr':'엔 알','nc':'엔 씨','lis':'엘 아이 에스','sort':'소트','vector':'벡터','queue':'큐','stack':'스택','push':'푸시','pop':'팝','top':'탑','front':'프런트','true':'트루','false':'폴스','for':'포','if':'이프','while':'와일','cin':'씨인','cout':'씨아웃','string':'스트링','map':'맵','set':'셋','pair':'페어','dist':'디스트','visited':'비지티드','mask':'마스크','mid':'미드','lo':'로우','hi':'하이','low':'로우','high':'하이','left':'레프트','right':'라이트','parent':'페어런트','find':'파인드','union':'유니언','size':'사이즈','sum':'섬','max':'맥스','min':'민','a형':'에이형','swea':'에스 더블유 이 에이','return':'리턴','lower':'로어','bound':'바운드','next':'넥스트','continue':'컨티뉴','break':'브레이크','used':'유즈드','endl':'엔드엘','getline':'겟라인','const':'콘스트','struct':'스트럭트','auto':'오토','greater':'그레이터','n':'엔','now':'나우','put':'풋','memo':'메모','size':'사이즈','seen':'신','pick':'픽','start':'스타트','ok':'오케이','best':'베스트','solve':'솔브','total':'토탈'}
MISS=set()
def read(t):
    t=re.sub(r'\*\*|`','',t)
    t=re.sub(r'\((-?\d+), ?(-?\d+)\)',lambda m:f'{num(m[1])}행 {num(m[2])}열',t)
    while re.search(r'\d,\d{3}',t): t=re.sub(r'(\d),(\d{3})(?=\D|$|,)',r'\1\2',t,count=1) if re.search(r'(\d),(\d{3})(?=\D|$|,)',t) else t.replace(',','',1)
    t=re.sub(r'(?<![\w)])-(\d)',r'마이너스 \1',t)
    for a,b in ((' <= ',' 이하 '),('++',' 더하기 '),(' + ',' 더하기 '),(' - ',' 빼기 '),(' × ',' 곱하기 '),(' = ',' ㅁ '),('%',' 퍼센트 ')):
        t=t.replace(a,b)
    t=re.sub(r'(\d+)\.(\d+)',lambda m:num(m[1])+'점 '+''.join(D[int(x)] for x in m[2]),t)
    t=re.sub(r'\d+',lambda m:num(m[0]) if len(m[0])<16 else m[0],t)
    def w(m):
        x=m[0].lower()
        if x in W: return W[x]
        if len(x)==1: return L[x]
        MISS.add(m[0]); return m[0]
    t=re.sub(r'C\+\+',W['c++'],t); t=re.sub(r'A형','에이형',t); t=re.sub(r'[A-Za-z]+',w,t)
    t=re.sub(r'(\S) ㅁ ',lambda m:m[1]+('은 ' if (ord(m[1])-44032)%28 else '는 ') if '가'<=m[1]<='힣' else m[1]+' 은 ',t)
    t=re.sub(r'[「」『』\[\]{}<>;&|*/#_()]',' ',t).replace('·',', '); return re.sub(r'\s+',' ',t).replace(' .','.').replace(' ,',',').strip()
def main(no,title,en,name=None):
    meta=dict(no=str(no),title=title,en=en,series=f'자료구조 · 알고리즘 · **{no}장**')
    if MISS: print('읽는 법이 없는 낱말:',sorted(MISS)); 
    a=sys.argv[1] if len(sys.argv)>1 else ''
    if a=='read': [print(c['cap'],'\n   ',c['say']) for s in S for c in s['caps']]; return
    if a=='sheet': vlib.sheet(meta,S,vlib.H+f'out/sheet{no:02d}'); return
    if MISS: sys.exit(1)
    vlib.build(meta,S,vlib.H+f'out/자료구조 알고리즘 {no}장 {name or title}.mp4')
