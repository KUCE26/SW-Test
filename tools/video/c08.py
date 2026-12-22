from cx import *
SY='설명은 합성 음성으로 읽어 드립니다.'
scene('개념 1 · sort','한 줄로 정렬하기','어디부터 어디까지',['작은 것부터 늘어놓는다','시작은 넣고, 끝은 뺀다','큰 것부터: `greater<int>()`','배열은 `a`와 `a + n`'])
cap('8장 정렬과 알고리즘 도구입니다. 직접 짜던 정렬이 한 줄이 됩니다.',[BIG('정렬도, 찾기도, 세기도','**이미 있는 도구로**')],0,say='팔장, 정렬과 알고리즘 도구입니다. 직접 짜던 정렬이 한 줄이 됩니다. '+SY)
S1=CO('#include <algorithm>\n\nvector<int> v = {5, 2, 8, 1};\nsort(v.begin(), v.end());\n\nfor (int x : v) cout << x << " ";',full='vector<int> v = {5, 2, 8, 1};\nsort(v.begin(), v.end());\n\nfor (int x : v) cout << x << " ";')
cap('어디부터 어디까지인지 알려 주면, 작은 것부터 늘어놓습니다.',S1(3,out=1),1)
cap('`end()`는 마지막 칸이 아니라 **그다음 자리**입니다. 시작은 넣고 끝은 뺀다고 기억합니다.',[A([1,2,5,8,''],{4:'w'},[[0,'begin'],[4,'end']],s=116)],2)
S2=CO('int a[4] = {5, 2, 8, 1}, n = 4;\n\nsort(a, a + n, greater<int>());\n\nfor (int x : a) cout << x << " ";')
cap('큰 것부터 놓으려면 셋째 자리에 `greater`를 줍니다. 배열이라면 `a`와 `a + n`을 적습니다.',S2(2,out=1),4)
scene('개념 2 · 비교 함수','나만의 순서로 정렬하기','a가 앞에 와야 하는가',['앞에 와야 하면 참','다르면 그 기준, 같으면 다음','완전히 같으면 거짓','한 번만 쓸 기준은 람다로'])
PL='struct Player { string name; int score; };\n'
CM=CO('bool cmp(const Player& a, const Player& b) {\n    if (a.score != b.score) return a.score > b.score;\n    return a.name < b.name;\n}\n\nsort(v.begin(), v.end(), cmp);',full=HEAD+PL+'bool cmp(const Player& a, const Player& b) {\n    if (a.score != b.score) return a.score > b.score;\n    return a.name < b.name;\n}\nint main(){vector<Player> v={{"park",80},{"lee",95},{"kim",80},{"choi",70}}; sort(v.begin(),v.end(),cmp); for(auto&p:v)cout<<p.name<<" ";}')
assert CM.out=='lee kim park choi '
cap('기준이 복잡하면 함수를 넘깁니다. 이 함수가 답할 것은 하나, `a`가 `b`보다 앞에 와야 하는가입니다.',CM(0,5),1)
cap('점수가 다르면 높은 쪽이 앞입니다. 점수가 같으면 이름이 사전에서 빠른 쪽이 앞입니다.',CM(1,2),2)
r0=[['park','80'],['lee','95'],['kim','80'],['choi','70']]; r1=[['lee','95'],['kim','80'],['park','80'],['choi','70']]
cap('점수가 80으로 같은 두 사람은 이름으로 갈려서, kim이 park보다 앞에 옵니다.',[[TB(['이름','점수'],r0)],[TB(['이름','점수'],r1,1)]],2,say='점수가 팔십으로 같은 두 사람은 이름으로 갈려서, 킴이 박보다 앞에 옵니다.')
WR=CO('return a.score >= b.score;   // 틀림: 같아도 참\nreturn a.score > b.score;    // 맞음: 같으면 거짓',full='cout << 1;')
cap('두 값이 완전히 같으면 반드시 거짓이어야 합니다. 등호를 붙이면 순서가 틀리거나 프로그램이 죽을 수 있습니다.',WR(0),3)
LM=CO('vector<int> v = {1, 9, 4, 7};\nint target = 6;\n\nsort(v.begin(), v.end(), [target](int a, int b) {\n    return abs(a - target) < abs(b - target);\n});\n\nfor (int x : v) cout << x << " ";')
assert LM.out=='7 4 9 1 '
cap('한 번만 쓸 기준이면 람다로 그 자리에 적습니다. 대괄호 안에 적은 바깥 변수를 안에서 쓸 수 있습니다.',LM(3,4,out=1),4)
scene('개념 3 · 찾고 세기','반복문 대신 쓰는 도구','자주 쓰는 네 가지',['`max_element`: 위치를 준다','앞에 `*`를 붙이면 값','`accumulate`: 처음 값이 타입을 정한다','`unique`는 정렬한 다음에'])
MX=CO('vector<int> v = {3, 9, 4};\nauto it = max_element(v.begin(), v.end());\n\ncout << *it << "\\n";               // 값\ncout << it - v.begin() << "\\n";    // 번호')
assert MX.out=='9\n1\n'
cap('가장 큰 값을 찾는 도구는 값이 아니라 **위치**를 돌려줍니다.',MX(1,out=1),1)
cap('앞에 `*`를 붙이면 그 자리의 값이고, 시작 위치를 빼면 번호입니다.',MX(3,4,out=1),2)
AC=CO('#include <numeric>\n\nvector<int> v = {2000000000, 2000000000};\n\ncout << accumulate(v.begin(), v.end(), 0LL) << "\\n";',full='vector<int> v = {2000000000, 2000000000};\n\ncout << accumulate(v.begin(), v.end(), 0LL) << "\\n";')
assert AC.out=='4000000000\n'
cap('합은 `accumulate`로 구합니다. 셋째 값이 합의 타입까지 정하므로, 큰 합에는 `0LL`을 줍니다.',AC(4,out=1),3)
assert run('vector<int> v={4,9,2,9,4}; sort(v.begin(),v.end()); v.erase(unique(v.begin(),v.end()),v.end()); for(int x:v)cout<<x;')=='249'
cap('중복을 지울 때는 먼저 정렬합니다. `unique`는 **이웃한** 같은 값만 하나로 모으기 때문입니다.',[[A([4,9,2,9,4],{},s=112,lab='처음')],[A([2,4,4,9,9],{},s=112,lab='`sort` 뒤')],[A([2,4,9,'?','?'],{0:'a',1:'a',2:'a',3:'w',4:'w'},s=112,lab='`unique` 뒤')]],4)
UQ=CO('sort(v.begin(), v.end());\nv.erase(unique(v.begin(), v.end()), v.end());',full='cout << 1;')
cap('`unique`는 크기를 줄이지 않습니다. 남은 꼬리는 `erase`로 잘라 냅니다. 이 두 줄을 한 벌로 외워 둡니다.',[UQ(1)[0],A([2,4,9],{0:'a',1:'a',2:'a'},s=112,lab='`erase` 뒤')],4)
scene('개념 4 · 순서와 경계','모든 순서, 그리고 이분 탐색','정렬한 다음에',['`next_permutation`: 다음 순서','`lower_bound`: 이상인 첫 자리','`upper_bound`: 초과인 첫 자리','먼저 정렬해 둔다'])
P=['abc','acb','bac','bca','cab','cba']
assert run('string s="abc"; do cout<<s<<" "; while(next_permutation(s.begin(),s.end()));')==' '.join(P)+' '
cap('모든 순서를 만드는 도구도 있습니다. 서로 다른 글자 세 개를 정렬해 두고 시작하면, 여섯 가지가 사전 순서로 나옵니다.',[FL(P,{i:'a'}) for i in range(6)] and [[FL(P,{i:'a'})] for i in range(6)],1)
PM=CO('string s = "abc";      // 정렬된 상태에서 시작\ndo {\n    cout << s << " ";\n} while (next_permutation(s.begin(), s.end()));')
cap('다음 순서가 없으면 거짓을 돌려주므로, 먼저 쓰고 나중에 묻는 `do while`로 돌립니다.',PM(1,3,out=1),1,say='다음 순서가 없으면 거짓을 돌려주므로, 먼저 쓰고 나중에 묻는 두 와일로 돌립니다.')
LB=CO('vector<int> v = {2, 4, 4, 4, 7, 9};\n\nint lo = lower_bound(v.begin(), v.end(), 4) - v.begin();\nint hi = upper_bound(v.begin(), v.end(), 4) - v.begin();\ncout << lo << " " << hi << " " << hi - lo << "\\n";')
assert LB.out=='1 4 3\n'
cap('정렬된 곳에서 4 **이상**인 첫 자리는 `lower_bound`, 4를 **넘는** 첫 자리는 `upper_bound`입니다.',[A([2,4,4,4,7,9],{1:'n',2:'b',3:'b',4:'a'},[[1,'lower'],[4,'upper']],s=112)],3)
cap('두 자리의 차이가 곧 4의 개수입니다. 반씩 버리며 찾으므로 칸이 많아도 빠릅니다.',LB(2,3,4,out=1),4)
scene('정리','도구를 고르기 전에','오늘 배운 것',['끝은 넣지 않는다','같으면 거짓','위치에는 `*`','`unique` 앞에 `sort`'])
cap('하려는 일을 먼저 적고, 도구를 고릅니다.',[TB(['하려는 일','쓰는 것'],[['순서대로 놓는다','`sort`'],['가장 큰 값의 자리','`max_element`'],['모두 더한다','`accumulate`'],['중복을 지운다','`sort`, `unique`, `erase`'],['정렬된 곳에서 찾는다','`lower_bound`']])],4,on=-1)
cap('이제 사이트에서 C++ 문법 8장의 여섯 문제를 풀어 보세요.',[BIG('① 사이트 **C++ 문법 8장** 여섯 문제','② 개념서 8장의 예제와 실수 점검')],4,on=-1,say='이제 사이트에서 C++ 문법 팔장의 여섯 문제를 풀어 보세요.')
if __name__=='__main__': main(8,'정렬과 algorithm','Sorting and Algorithms','정렬과 알고리즘 도구')
