from cx import *
SY='설명은 합성 음성으로 읽어 드립니다.'
PL='struct Player {\n    string name;\n    int score = 0;\n};'
scene('개념 1 · struct','함께 다니는 값을 묶기','구조체의 모양',['관련 있는 값을 하나로','이름이 곧 타입이 된다','점을 찍어 안의 값을 쓴다','정의 끝에 세미콜론'])
cap('7장 구조체와 페어입니다. 늘 함께 다니는 값을 하나로 묶는 방법입니다.',[BIG('이름과 점수, 행과 열','**하나로 묶는다**')],0,say='칠장, 구조체와 페어입니다. 늘 함께 다니는 값을 하나로 묶는 방법입니다. '+SY)
cap('이름과 점수를 배열 두 개에 따로 두면, 순서를 바꿀 때마다 둘을 함께 옮겨야 합니다. 묶으면 하나로 움직입니다.',[[A(['kim','lee','park'],{},s=150,idx=False,lab='이름'),A([80,95,95],{},s=150,idx=False,lab='점수')],[TB(['사람','이름','점수'],[['0번','kim','80'],['1번','lee','95'],['2번','park','95']])]],1)
S1=CO(PL+'\n\nint main() {\n    Player a = {"kim", 80};\n    cout << a.name << " " << a.score << "\\n";\n}')
cap('C++에서는 `typedef` 없이 구조체 이름이 바로 타입이 됩니다. 정의 끝의 세미콜론을 잊지 마세요.',S1(0,3),2,on=1)
cap('중괄호에 적은 순서대로 값이 들어갑니다. 안의 값은 점을 찍어 씁니다.',S1(6,7,out=1),3)
CP=CO('Player a = {"kim", 80};\nPlayer b = a;          // 통째로 복사\nb.score = 95;\n\ncout << a.score << " " << b.score << "\\n";',full=HEAD+PL+'\nint main(){\nPlayer a = {"kim", 80};\nPlayer b = a;\nb.score = 95;\ncout << a.score << " " << b.score << "\\n";\n}')
assert CP.out=='80 95\n'
cap('`b = a`는 안의 값을 모두 복사합니다. 그래서 `b`를 고쳐도 `a`는 그대로입니다.',CP(1,2,out=1),3,say='비에 에이를 넣으면 안의 값이 모두 복사됩니다. 그래서 비를 고쳐도 에이는 그대로입니다.')
scene('개념 2 · 견주기','무엇이 앞서는지 정하기','operator<',['그냥은 견줄 수 없다','다르면 그 기준으로 정한다','같으면 다음 기준으로','`<=`와 `>=`는 쓰지 않는다'])
bad=run(PL+'\nint main() { Player a, b; if (a < b) cout << 1; }',err=True); m=re.search(r"error: (no match for .operator<.)",bad); assert m
cap('구조체 두 개를 그냥 견주면 컴파일 오류가 납니다. 무엇을 먼저 볼지 정해 주지 않았기 때문입니다.',[code('if (a < b) ...',32)(0)[0],OUT("error: no match for 'operator<'",'컴파일러의 답')],1)
OPC='struct Player {\n    string name;\n    int score = 0;\n\n    bool operator<(const Player& o) const {\n        if (score != o.score) return score > o.score;\n        return name < o.name;\n    }\n};'
OP=CO(OPC,post='int main() { Player k={"kim",80},l={"lee",95},p={"park",95}; cout << (l<k) << (k<l) << (l<p) << (p<l) << (l<l); }')
assert OP.out=='10100'
cap('그래서 부등호의 뜻을 직접 적습니다. 여기서는 작다가 아니라 **앞선다**로 읽습니다.',OP(4),1)
cap('점수가 다르면 높은 쪽이 앞섭니다.',OP(5),2)
cap('점수가 같으면 이름을 보고, 사전에서 빠른 쪽이 앞섭니다.',OP(6),3)
cap('모든 기준이 같으면 거짓이 되어야 합니다. 그래서 등호가 붙은 부등호는 쓰지 않습니다.',OP(5,6),4)
scene('개념 3 · pair','이미 만들어진 두 칸 묶음','first와 second',['칸 이름은 `first`, `second`','첫째 칸부터 견준다','대괄호로 풀어 받는다','값 두 개를 돌려줄 때'])
P1=CO('pair<string, int> p = {"kim", 80};\n\ncout << p.first << " " << p.second << "\\n";')
cap('값 두 개만 묶을 때는 `pair`가 간단합니다. 두 칸의 이름은 `first`와 `second`로 정해져 있습니다.',P1(0,2,out=1),1)
assert run('vector<pair<int,int>> v={{4,1},{3,9},{3,2}}; sort(v.begin(),v.end()); for(auto[a,b]:v)cout<<a<<b<<" ";')=='32 39 41 '
cap('`pair`는 견주는 순서가 이미 정해져 있습니다. 첫째 칸을 보고, 같을 때만 둘째 칸을 봅니다.',[[FL(['{4, 1}','{3, 9}','{3, 2}']),TX('넣은 순서',28)],[FL(['{3, 2}','{3, 9}','{4, 1}'],{0:'a'}),TX('작은 것부터 놓으면',28)]],2)
SB=CO('pair<string, int> p = {"kim", 80};\n\nauto [name, score] = p;      // 복사해서 푼다\nauto& [n2, s2] = p;          // 원래 칸을 가리킨다\ns2 = 95;\n\ncout << score << " " << p.second << "\\n";')
assert SB.out=='80 95\n'
cap('대괄호로 두 칸을 한꺼번에 풀어 받을 수 있습니다. `auto`는 복사이고, `auto&`는 원래 칸입니다.',SB(2,3,4,out=1),3)
DV=CO('pair<int, int> divide(int a, int b) {\n    return {a / b, a % b};\n}\n\nint main() {\n    auto [q, r] = divide(17, 5);\n    cout << q << " " << r << "\\n";\n}')
assert DV.out=='3 2\n'
cap('함수가 값 두 개를 돌려줄 때도 편합니다. 몫과 나머지를 한 번에 돌려줍니다.',DV(1,5,out=1),4)
scene('개념 4 · 목록','묶음이 여러 개일 때','가장 앞서는 것 고르기',['`vector`에 담는다','첫 번째를 답으로 둔다','더 앞서면 바꾼다'])
VP=CO('vector<pair<int, int>> v;\nv.push_back({1, 2});\nv.push_back({0, 4});\n\nfor (const auto& [r, c] : v)\n    cout << r << "행 " << c << "열\\n";')
cap('실제 문제에서는 묶음이 여러 개 들어옵니다. 벡터에 담고, 꺼낼 때 두 칸을 바로 풀어 받습니다.',VP(1,2,4,out=1),1)
L=[('kim',80),('lee',95),('park',95),('choi',70)]
def tb(i,b): return [TB(['차례','이름','점수'],[[str(k+1),n,str(s)] for k,(n,s) in enumerate(L)],i),V(['지금 답',L[b][0],1])]
cap('가장 앞서는 사람을 고를 때는, 첫 번째를 답으로 두고 시작합니다.',tb(0,0),2)
cap('더 앞서는 사람이 나오면 답을 바꿉니다. lee는 점수가 더 높으니 바꿉니다.',tb(1,1),3)
cap('park은 점수가 같고 이름이 뒤라서, choi는 점수가 낮아서 바꾸지 않습니다. 답은 lee입니다.',[tb(2,1),tb(3,1)],3,say='박은 점수가 같고 이름이 뒤라서, 최는 점수가 낮아서 바꾸지 않습니다. 답은 리입니다.')
scene('정리','무엇으로 묶을까','오늘 배운 것',['정의 끝에 세미콜론','앞선다의 뜻을 정한다','`pair`는 첫째 칸부터','`auto&`는 원래 칸'])
cap('값 두 개를 잠깐 묶으면 `pair`, 이름이 필요하거나 칸이 많으면 구조체입니다.',[TB(['상황','쓰는 것'],[['행과 열, 거리와 번호','`pair<int, int>`'],['칸이 셋 이상이다','`struct`'],['나만의 순서가 필요하다','`struct`와 `operator<`']])],4,on=-1)
cap('이제 사이트에서 C++ 문법 7장의 여섯 문제를 풀어 보세요.',[BIG('① 사이트 **C++ 문법 7장** 여섯 문제','② 개념서 7장의 예제와 실수 점검')],4,on=-1,say='이제 사이트에서 C++ 문법 칠장의 여섯 문제를 풀어 보세요.')
if __name__=='__main__': main(7,'구조체와 pair','Structs and Pairs','구조체와 페어')
