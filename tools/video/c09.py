from cx import *
SY='설명은 합성 음성으로 읽어 드립니다.'
scene('개념 1 · 줄 세우기','stack, queue, deque','꺼내는 순서',['`stack`: 나중 것부터 `top`','`pop`은 값을 주지 않는다','`queue`: 먼저 것부터 `front`','`deque`: 양쪽에서'])
cap('9장 STL 그릇입니다. 직접 만들던 스택과 큐가 이미 준비되어 있습니다.',[BIG('어떤 순서로 **꺼낼** 것인가','그것이 그릇을 정한다')],0,say='구장, 표준 그릇입니다. 직접 만들던 스택과 큐가 이미 준비되어 있습니다. '+SY)
cap('스택은 `push`로 넣고, `top`으로 맨 위를 봅니다. 1, 2, 3을 넣으면 맨 위는 3입니다.',[[ST([1,2,3][:k],{k-1:'n'})] for k in (1,2,3)],1)
S1=CO('stack<int> st;\nst.push(1);\nst.push(2);\nst.push(3);\n\nwhile (!st.empty()) {\n    cout << st.top() << " ";    // 먼저 읽고\n    st.pop();                   // 버린다\n}')
cap('`pop`은 버리기만 하고 값을 주지 않습니다. 필요하면 `top`을 먼저 읽습니다.',S1(6,7,out=1),2)
cap('비어 있을 때 `top`이나 `pop`을 부르면 안 됩니다. 그래서 `empty()`로 먼저 확인합니다.',S1(5,out=1),2)
cap('큐는 줄 서기입니다. 뒤에 넣고, `front`로 맨 앞을 보고, `pop`으로 앞에서 뺍니다.',[[Q([1],n=[0])],[Q([1,2],n=[1])],[Q([1,2,3],n=[2])],[Q([2,3],1)],[Q([3],2)]],3)
DQ=CO('deque<int> d;\nd.push_back(2);\nd.push_back(3);\nd.push_front(1);      // 앞에도 넣는다\nd.pop_back();         // 뒤에서도 뺀다\n\nfor (int x : d) cout << x << " ";')
assert DQ.out=='1 2 '
cap('앞뒤 양쪽에서 넣고 빼야 하면 `deque`입니다. 이름은 덱이라고 읽습니다.',DQ(3,4,out=1),4,say='앞뒤 양쪽에서 넣고 빼야 하면 이 그릇입니다. 이름은 덱이라고 읽습니다.')
scene('개념 2 · 우선순위 큐','가장 큰 것부터 나오는 그릇','priority_queue',['기본은 큰 것부터','작은 것부터: `greater<int>`','`pair`는 첫째 칸부터 견준다','볼 수 있는 것은 `top` 하나'])
H1=CO('priority_queue<int> pq;\npq.push(3);\npq.push(9);\npq.push(4);\n\nwhile (!pq.empty()) {\n    cout << pq.top() << " ";\n    pq.pop();\n}')
assert H1.out=='9 4 3 '
cap('우선순위 큐는 넣은 순서와 상관없이, 가장 큰 것부터 나옵니다.',H1(1,2,3,out=1),1)
H2=CO('priority_queue<int, vector<int>, greater<int>> pq;\npq.push(3);\npq.push(9);\npq.push(4);\n\nwhile (!pq.empty()) {\n    cout << pq.top() << " ";\n    pq.pop();\n}')
assert H2.out=='3 4 9 '
cap('작은 것부터 꺼내려면 자리 세 개를 모두 적습니다. 길지만 이 한 줄을 그대로 외워 둡니다.',H2(0,out=1),2)
assert run('priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>> q; q.push({7,1});q.push({3,2});q.push({3,0}); while(!q.empty()){cout<<q.top().first<<q.top().second<<" ";q.pop();}')=='30 32 71 '
cap('시간과 번호를 `pair`로 묶어 작은 것부터 꺼내면, 시간이 빠른 것이 먼저이고 같으면 번호가 작은 것입니다.',[[FL(['(7, 1)','(3, 2)','(3, 0)']),TX('넣은 순서  (시간, 번호)',28)],[FL(['(3, 0)','(3, 2)','(7, 1)'],{0:'a'}),TX('나오는 순서  (시간, 번호)',28)]],3)
scene('개념 3 · set과 map','있는지 묻고, 이름으로 찾기','늘 정렬된 그릇',['`set`: 중복 없이 모은다','`count`: 있으면 1, 없으면 0','`map`: 이름마다 값 하나','`m[key]`는 없으면 만든다'])
T1=CO('set<int> s;\nfor (int x : {5, 2, 5, 8}) s.insert(x);\n\nfor (int x : s) cout << x << " ";\ncout << "/ " << s.count(5) << " " << s.count(7) << "\\n";')
assert T1.out=='2 5 8 / 1 0\n'
cap('`set`은 중복을 버리고 늘 정렬해 둡니다. 5를 두 번 넣어도 하나만 남습니다.',T1(1,3,out=1),1,say='셋이라는 그릇은 중복을 버리고 늘 정렬해 둡니다. 오를 두 번 넣어도 하나만 남습니다.')
cap('들어 있는지 물을 때는 `count`를 씁니다. 있으면 1, 없으면 0입니다.',T1(4,out=1),2)
ws=['nut','bolt','nut','gear','nut']; fr=[]; cn={}
for w in ws: cn[w]=cn.get(w,0)+1; fr.append([V(['읽은 낱말',w,1]),TB(['키','값'],[[k,str(cn[k])] for k in sorted(cn)],sorted(cn).index(w))])
cap('`map`은 이름표마다 값을 하나씩 둡니다. 낱말이 나올 때마다 1을 더하면 개수가 됩니다.',fr,3)
M1=CO('map<string, int> cnt;\nstring w;\nwhile (cin >> w) cnt[w]++;\n\nfor (const auto& [word, c] : cnt)\n    cout << word << " " << c << "\\n";',inp='nut bolt nut gear nut\n',si=0)
assert M1.out=='bolt 1\ngear 1\nnut 3\n'
cap('처음 보는 낱말은 0인 칸이 저절로 생긴 다음 1이 됩니다. 꺼낼 때는 사전 순서로 나옵니다.',M1(2,4,out=1),3)
M2=CO('map<string, int> m;\n\nif (m["nut"] == 0) cout << "none ";   // 읽기만 했는데\ncout << m.size() << "\\n";              // 칸이 생겼다\n\nif (m.count("bolt") == 0) cout << "none ";\ncout << m.size() << "\\n";')
assert M2.out=='none 1\nnone 1\n'
cap('그런데 대괄호로 읽기만 해도 칸이 생깁니다. 있는지만 볼 때는 `count`를 씁니다.',M2(2,3,5,out=1),4)
scene('개념 4 · 고르기','무엇을 자주 하는가','그릇 고르는 법',['하는 일을 먼저 적는다','번호로 읽으면 `vector`','범위가 작은 수는 배열로 센다','훑는 동안 지우지 않는다'])
cap('그릇의 이름보다, 무엇을 자주 하는지를 먼저 적어 봅니다.',[TB(['자주 하는 일','그릇'],[['번호로 읽기, 뒤에 붙이기','`vector`'],['가장 최근 것 / 먼저 온 것 꺼내기','`stack` / `queue`'],['가장 크거나 작은 것 꺼내기','`priority_queue`'],['있는지 묻기 / 이름마다 값 두기','`set` / `map`']])],2,on=0)
cap('이름표가 1부터 100까지의 수라면 `map`보다 배열이 더 빠르고 간단합니다.',[A([0,2,0,1,3],{},s=112,base=1,lab='`int cnt[101];`  번호가 곧 이름표')],3)
cap('범위 기반 `for`로 훑는 동안 그 그릇에서 지우면 안 됩니다. 지울 것을 모아 두었다가 끝난 뒤에 지웁니다.',[FL(['훑으며 표시','다 훑는다','모아 둔 것을 지운다'],{2:'a'})],4)
scene('정리','꺼내는 순서로 고른다','오늘 배운 것',['비었는지 먼저 확인','`pop` 전에 값을 읽는다','작은 것부터는 `greater`','있는지는 `count`'])
cap('이 그릇들은 자료구조와 알고리즘 문제에서 계속 다시 만납니다.',[BIG('괄호 짝 맞추기는 `stack`','가까운 곳부터 찾기는 `queue`','길이가 제각각인 최단 경로는 `priority_queue`')],4,on=-1)
cap('이제 사이트에서 C++ 문법 9장의 여섯 문제를 풀어 보세요.',[BIG('① 사이트 **C++ 문법 9장** 여섯 문제','② 개념서 9장의 예제와 실수 점검')],4,on=-1,say='이제 사이트에서 C++ 문법 구장의 여섯 문제를 풀어 보세요.')
if __name__=='__main__': main(9,'STL 그릇','STL Containers')
