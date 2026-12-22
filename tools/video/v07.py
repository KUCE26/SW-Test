from vk import *
scene('개념 1 · 상태 트리','고르고, 들어가고, 되돌리기','백트래킹의 생각',['한 번에 하나씩 고른다','고른 채로 다음 자리로 들어간다','끝나면 고른 것을 되돌린다','다음 후보를 고른다'])
P={'':[500,38,'시작']}
X0={'A':150,'B':500,'C':850}
for a in 'ABC':
    P[a]=[X0[a],148,a]
    o=[x for x in 'ABC' if x!=a]
    for i,b in enumerate(o):
        P[a+b]=[X0[a]+(-85 if i==0 else 85),264,b]; P[a+b+o[1-i]]=[X0[a]+(-85 if i==0 else 85),378,o[1-i]]
ED=[(k[:-1],k) for k in P if k]
order=[]
def walk(k):
    order.append((k,'in'))
    for c in sorted([x for x in P if len(x)==len(k)+1 and x.startswith(k)]): walk(c)
    order.append((k,'out'))
walk('')
def tr(i,h=414):
    seen=[k for k,t in order[:i+1] if t=='in']; path=[]; 
    for k,t in order[:i+1]: path.append(k) if t=='in' else path.pop()
    cur=path[-1] if path else ''; n={('r' if k=='' else k):[p[0],p[1],p[2],'n' if k==cur else 'a' if k in path else 'b' if k in seen else 'w'] for k,p in P.items()}
    return GR(n,[['r' if a=='' else a,b,None,'on' if b in path else '' if b in seen else 'off'] for a,b in ED],1000,h,r=30),cur,[k for k in seen if len(k)==3]
def tv(i): g,cur,done=tr(i); return [g,V(['지금 줄',cur or '-',1],['완성',' '.join(done) or '-'])]
idx={(k,t):i for i,(k,t) in enumerate(order)}
cap('7장 백트래킹입니다. 하나씩 골라 보고, 끝나면 되돌린 다음 다른 것을 골라 봅니다.',[tr(0)[0]],0,say='칠장, 백트래킹입니다. 하나씩 골라 보고, 끝나면 되돌린 다음 다른 것을 골라 봅니다. 설명은 합성 음성으로 읽어 드립니다.')
cap('A, B, C를 한 줄로 세우는 방법을 모두 만들어 봅니다. 고를 때마다 갈래가 나뉘어 나무 모양이 됩니다.',tv(0),1,on=-1)
cap('첫 자리에 A를 고르고 들어갑니다. 둘째 자리에 B, 셋째 자리에 C를 고르면 하나가 완성됩니다.',[tv(i) for i in range(1,4)],2)
cap('이제 되돌립니다. C를 빼고, B도 뺍니다. 둘째 자리의 다음 후보는 C입니다.',[tv(i) for i in range(4,idx[('AC','in')]+1)],3)
cap('A로 시작하는 것을 모두 보았으면, A도 되돌리고 B로 시작합니다.',[tv(i) for i in range(idx[('AC','in')]+1,idx[('BAC','in')]+1)],4,on=2)
cap('같은 일을 되풀이하면 갈래를 하나도 빠뜨리지 않고 모두 돕니다. 여섯 가지가 완성되었습니다.',[tv(i) for i in range(idx[('BAC','in')]+1,len(order)-1)],4)
scene('개념 2 · 순서','고른 것을 그대로 되돌린다','세 걸음',['다 골랐으면 출력하고 돌아간다','① 고른다','② 들어간다','③ 되돌린다'])
C=PS('**고르기**():\n    다 골랐으면 출력하고 돌아간다\n    후보마다 되풀이:\n        이미 쓴 것이면 건너뛴다\n        ① 줄에 붙이고, 썼다고 표시한다\n        ② **고르기**()\n        ③ 줄에서 떼고, 표시를 지운다')
cap('순서로 적어 봅니다. 정해진 개수를 다 골랐으면 출력하고 돌아갑니다.',C(1),1)
cap('이미 줄에 있는 것은 건너뜁니다. 그래서 썼다는 표시가 필요합니다.',C(3),1)
cap('고르면서 두 가지를 바꿨습니다. 줄에 붙이고, 표시를 켰습니다.',C(4),2)
cap('자신을 불러 다음 자리로 들어갑니다. 돌아왔을 때는 그 아래의 갈래를 모두 본 뒤입니다.',C(5),3)
cap('그리고 바꾼 것을 **모두** 되돌립니다. 하나라도 빠뜨리면 다음 갈래가 엉망이 됩니다.',C(6),4)
scene('개념 3 · 조합','순서를 따지지 않을 때','시작 번호',['`AB`와 `BA`가 같은 것이면 조합','뒤에 있는 것만 고른다','시작 번호를 넘긴다','썼다는 표시가 필요 없다'])
from itertools import combinations
it='ABCD'; L=[]
for c in combinations(range(4),2): L.append([A(list(it),{i:'n' for i in c},[[c[1]+1,'다음 시작']] if c[1]<3 else None,s=120),V(['고른 것',''.join(it[i] for i in c),1])])
cap('네 명 가운데 두 명을 뽑습니다. A와 B를 뽑은 것과, B와 A를 뽑은 것은 같습니다.',[A(list(it),{0:'n',1:'n'},s=120)],1)
cap('그래서 방금 고른 것보다 **뒤에 있는 것만** 고르게 합니다. 그러면 같은 묶음이 두 번 나오지 않습니다.',L,2)
cap('다음으로 넘기는 번호는 **방금 고른 것의 다음**입니다. 시작 번호의 다음을 넘기는 실수가 많습니다.',PS('**뽑기**(시작 번호):\n    다 골랐으면 출력하고 돌아간다\n    `i`를 시작 번호부터 끝까지:\n        `i`번을 고른다\n        **뽑기**(`i + 1`)\n        `i`번을 되돌린다')(0,2,4),3)
scene('예제 · 자리 놓기','놓을 수 있는지 먼저 묻는다','규칙 검사',['한 행에 하나씩 놓는다','열이 겹치면 안 된다','윗줄과 대각선으로 붙으면 안 된다','안 되면 들어가지 않는다'])
N=4;F=[];col=[];ways=[0]
def ok(r,c): return c not in col and not (r and abs(col[r-1]-c)==1)
def pic(r=None,c=None,bad=False):
    v=[['']*4 for _ in range(4)];mk={}
    for y,x in enumerate(col): v[y][x]='●'; mk[f'{y},{x}']='b'
    if r is not None: v[r][c]='×' if bad else '●'; mk[f'{r},{c}']='a' if bad else 'n'
    return [G(v,mk,112,True),V(['찾은 방법',ways[0],ways[0]>0 and len(col)==4])]
def sol(r):
    if r==N: ways[0]+=1; F.append((pic(),'full')); return
    for c in range(N):
        if not ok(r,c): F.append((pic(r,c,True),'bad')); continue
        F.append((pic(r,c),'put')); col.append(c); sol(r+1); col.pop(); F.append((pic(),'undo'))
P0=pic(); sol(0); k=[i for i,x in enumerate(F) if x[1]=='full'][0]; i1=[i for i,x in enumerate(F) if x[1]=='undo']
u0=next(i for i in i1 if all(f[0][0]['v'][0][q]=='' for f in [F[i]] for q in range(4)))
cap('네 줄 네 칸 판의 각 행에 말을 하나씩 놓습니다. 열이 겹치거나, 윗줄과 대각선으로 붙으면 안 됩니다.',P0,3)
cap('첫 행의 첫 칸에 놓고 다음 행으로 갑니다. 놓을 수 없는 칸은 아예 들어가지 않습니다.',[F[i][0] for i in range(0,6)],4)
cap('어느 칸에도 놓을 수 없으면 윗줄로 돌아가 말을 옮깁니다. 첫 칸에서 시작한 길은 모두 막혔습니다.',[F[i][0] for i in range(6,u0+1)],4)
cap('첫 행을 둘째 칸으로 옮기자, 네 행을 모두 놓는 방법이 나왔습니다.',[F[i][0] for i in range(u0+1,k+1)],4)
S_=PS('**놓아도 되는가**(행, 열):\n    같은 열에 이미 있으면 안 된다\n    윗줄의 말과 대각선으로 붙으면 안 된다\n    그 밖에는 된다')
cap('놓아도 되는지 묻는 부분을 함수로 따로 만들어 두면, 규칙이 바뀌어도 그 함수만 고치면 됩니다.',S_(0,1,2,3),3)
scene('개념 4 · 가지치기','가망 없는 갈래는 자른다','가지치기',['더 나아질 수 없으면 돌아간다','검사는 함수의 맨 앞에서','음수가 섞이면 조건을 다시 본다'])
cap('가장 작은 합을 찾는데 이미 8을 찾았다면, 합이 9가 된 갈래는 더 들어가 볼 필요가 없습니다. 합은 더 커지기만 하기 때문입니다.',[V(['지금까지의 최선','8'],['지금 합','9',1]),TX('더 들어가도 9보다 작아지지 않는다 → **돌아간다**',30)],1)
cap('맨 앞에 이 검사만 넣어도 훨씬 빨라질 수 있습니다. 단, 음수를 더할 수 있는 문제에서는 쓸 수 없습니다.',PS('**고르기**(지금 합):\n    지금 합이 최선 이상이면 바로 돌아간다\n    … 나머지는 그대로')(1),3)
scene('정리','백트래킹의 세 걸음','오늘 배운 것',['고른다, 들어간다, 되돌린다','순서가 있으면 썼다는 표시','순서가 없으면 시작 번호','규칙 검사는 들어가기 전에'])
cap('고르고, 들어가고, 되돌립니다. 이 세 걸음이 모든 백트래킹의 뼈대입니다.',[FL(['고른다','들어간다','되돌린다'],{0:'b',1:'a',2:'b'})],1)
cap('이제 순열의 세 걸음을 스스로 적어 본 다음, 사이트 7단원 1번 문제를 풀어 보세요.',[BIG('① 순열의 세 걸음 적어 보기','② 사이트 **7단원 1번 · 2번** (빈칸)','③ 개념서 7장의 예제와 실수 점검')],4,on=-1,say='이제 순열의 세 걸음을 스스로 적어 본 다음, 사이트 칠단원 일번 문제를 풀어 보세요.')
if __name__=='__main__': main(7,'백트래킹','Backtracking')
