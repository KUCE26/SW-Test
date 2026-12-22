#include <iostream>
#include <map>
#include <set>
#include <string>
using namespace std;

int main() {
//[set
    set<int> s;
    for (int x : {5, 2, 9, 2, 5}) s.insert(x);   // 중복은 무시
    cout << s.size() << "\n";                    // 3
    for (int x : s) cout << x << " ";            // 2 5 9
    cout << "\n";
    cout << s.count(5) << " " << s.count(4) << "\n";  // 1 0
    s.erase(5);
    cout << *s.begin() << " " << *s.rbegin() << "\n";  // 2 9
    auto it = s.lower_bound(3);                  // 3 이상 첫 값
    if (it != s.end()) cout << *it << "\n";      // 9
//]
//[map
    map<string, int> m;
    m["nut"] = 3;
    m["bolt"]++;                 // 없으면 0에서 시작해 1
    m["nut"] += 2;
    for (const auto& [key, value] : m) {
        cout << key << " " << value << "\n";     // 키 순서
    }
//]
//[trap
    cout << m.count("gear") << "\n";  // 0
    cout << m["gear"] << "\n";        // 0, 그런데 gear 가 생긴다
    cout << m.count("gear") << " " << m.size() << "\n";  // 1 3
    auto f = m.find("pin");           // 찾기만 한다
    if (f == m.end()) cout << "no pin\n";
//]
    return 0;
}
