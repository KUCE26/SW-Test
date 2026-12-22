"""C++ 기초 문법 영상 도구. vk 에 코드 상자(실제로 컴파일 · 실행한 출력까지)와 기호 읽기를 더한다.
화면에 나오는 코드는 모두 g++ -std=c++17 로 컴파일하고, 출력 상자에는 그 결과를 그대로 넣는다."""
import vk,re,os,sys,hashlib,subprocess
from vk import *
RD=vlib.H+'run/'; os.makedirs(RD,exist_ok=True)
HEAD=''.join(f'#include <{h}>\n' for h in 'iostream iomanip string vector algorithm functional numeric utility tuple stack queue deque set map cstdlib cstdio climits cctype cassert'.split())+'using namespace std;\n'
vk.W.update({'do':'두','banana':'바나나','na':'엔에이','kim':'킴','lee':'리','cin':'씨인','cout':'씨아웃','cerr':'씨에러','endl':'엔드엘','iostream':'아이오스트림','stdio':'에스티디아이오','std':'에스티디','main':'메인','printf':'프린트에프','scanf':'스캔에프','getline':'겟라인','ignore':'이그노어','fixed':'픽스드','setprecision':'셋프리시전','double':'더블','char':'캐릭터','bool':'불','ll':'엘엘','switch':'스위치','case':'케이스','void':'보이드','const':'콘스트','swap':'스왑','erase':'이레이스','begin':'비긴','end':'엔드','resize':'리사이즈','reverse':'리버스','substr':'섭스트링','npos':'엔포스','stoi':'에스투아이','to':'투','first':'퍼스트','second':'세컨드','tuple':'튜플','pair':'페어','operator':'오퍼레이터','typedef':'타입데프','accumulate':'어큐뮬레이트','unique':'유니크','permutation':'퍼뮤테이션','element':'엘리먼트','upper':'어퍼','deque':'덱','insert':'인서트','count':'카운트','key':'키','nullptr':'널포인터','error':'에러','empty':'엠프티','back':'백','greater':'그레이터','int':'인트','long':'롱','struct':'스트럭트','while':'와일','for':'포','auto':'오토','algorithm':'알고리즘','priority':'프라이어리티','log':'로그','segmentation':'세그멘테이션','fault':'폴트','sort':'소트','find':'파인드','size':'사이즈','push':'푸시','name':'네임','score':'스코어'})
K={'"\\n"':'역슬래시 엔','%d':'퍼센트 디','.h':'점 에이치',"'a'":'글자 에이',"'0'":'글자 영','&&':'앤드 두 개','&':'앤드 기호','*':'별표','%':'퍼센트 기호','/':'나누기 기호','==':'등호 두 개','=':'등호 하나','<':'부등호','<=':'작거나 같다는 부등호','>=':'크거나 같다는 부등호','<<':'왼쪽 화살표','>>':'오른쪽 화살표','->':'화살표','+':'더하기','-':'마이너스','^':'꺾쇠 기호','|':'세로줄','#':'샵','1LL':'일 엘엘','0LL':'영 엘엘','int&':'인트 앤드 기호','auto&':'오토 앤드 기호','const &':'콘스트 앤드 기호','operator<':'오퍼레이터 부등호','greater<int>':'그레이터 인트','stdio.h':'에스티디아이오 점 에이치','std::cout':'에스티디 씨아웃'}
def tok(t):
    if t in K: return K[t]
    for a,b in (('"\\n"','역슬래시 엔'),('<<',' 왼쪽 화살표 '),('>>',' 오른쪽 화살표 '),('->',' 화살표 '),('&&',' 앤드 앤드 '),('::',' '),('()',''),('"',''),("'",'')): t=t.replace(a,b)
    return re.sub(r'(?<=[A-Za-z\]])\.(?=[A-Za-z])',' 점 ',t)
def rd(c): c=c.replace('C++','씨 플러스플러스'); return vk.read(re.sub(r'`([^`]+)`',lambda m:' '+tok(m[1])+'\x01',c)).replace(' \x01','').replace('\x01','').replace('  ',' ').strip()
def cap(c,figs,nn,on=None,say=None,**k):
    if figs and isinstance(figs[0],dict): figs=[figs]
    vk.S[-1]['caps'].append(dict(cap=c,figs=figs,nn=nn,on=nn-1 if on is None else on,say=rd(say or c),**k))
def OUT(v,lab='출력'): return dict(t='io',v=str(v).rstrip('\n'),lab=lab)
def run(src,inp='',err=False):
    full=src if 'int main' in src and '#include' in src else HEAD+src if 'int main' in src else HEAD+'int main() {\n'+src+'\n}\n'
    f=RD+hashlib.md5((full+'|'+inp+str(err)).encode()).hexdigest()
    if not os.path.exists(f+'.o'):
        open(f+'.cpp','w').write(full); r=subprocess.run(['g++','-std=c++17','-w','-o',f,f+'.cpp'],capture_output=True,text=True)
        if err: assert r.returncode; o=r.stderr
        else: assert r.returncode==0,r.stderr[:900]+'\n'+src; q=subprocess.run([f],input=inp,capture_output=True,text=True,timeout=5); assert q.returncode==0,(q.returncode,src); o=q.stdout; os.remove(f)
        open(f+'.o','w').write(o)
    return open(f+'.o').read()
class CO:
    """CO(보이는 코드, pre=앞에 숨긴 코드, post=뒤에 숨긴 코드, inp=입력). co(1,2) → 1·2번 줄을 밝힌 코드, co(1,out=1) → 출력 상자까지"""
    def __init__(s,src,pre='',post='',inp='',size=30,full=None,si=1):
        s.v=src.strip('\n').split('\n'); s.inp=inp; s.out=run(full if full is not None else pre+src.strip('\n')+'\n'+post,inp)
        w=lambda l:sum(1.67 if ord(c)>0x1100 else 1 for c in l); box=lambda t:34*(t.rstrip('\n').count('\n')+1)+78 if t else 0
        s.s=min(size,int(1010/(.6*max(map(w,s.v)))),int((560-box(s.out)-box(inp if si else ''))/1.4/len(s.v))); assert s.s>=20,('글자가 작다',s.s,src)
    def __call__(s,*on,out=0,inp=0): return [dict(t='code',v=s.v,on=list(on),s=s.s)]+([OUT(s.inp,'입력')] if inp else [])+([OUT(s.out)] if out else [])
def lint():
    J={'은':'은는','는':'은는','이':'이가','가':'이가','을':'을를','를':'을를','과':'과와','와':'과와'}; bad=0
    for s in vk.S:
        for c in s['caps']:
            for m in re.finditer(r'`([^`]+)`(은|는|이|가|을|를|과|와|으로|로)(?![가-힣])',c['cap']):
                r=vk.read(tok(m[1])); r=re.sub(r'[^가-힣]','',r); b=(ord(r[-1])-44032)%28 if r else 0; j=m[2]
                want=J[j][0 if b else 1] if j in J else ('으로' if b and b!=8 else '로')
                if want!=j: bad+=1; print('조사',m[0],'→',want,'|',r,'|',c['cap'][:30])
    return bad
def main(no,title,en,name=None):
    meta=dict(no=str(no),title=title,en=en,series=f'C++ 기초 문법 · **{no}장**'); a=sys.argv[1] if len(sys.argv)>1 else ''
    if vk.MISS: print('읽는 법이 없는 낱말:',sorted(vk.MISS))
    n=lint()
    if a=='read': [print(c['cap'],'\n   ',c['say']) for s in vk.S for c in s['caps']]; return
    if a=='sheet': vlib.sheet(meta,vk.S,vlib.H+f'out/csheet{no:02d}'); return
    if vk.MISS or n: sys.exit(1)
    vlib.build(meta,vk.S,vlib.H+f'out/CPP 기초 문법 {no:02d}장 {name or title}.mp4')
