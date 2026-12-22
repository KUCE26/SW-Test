#include <iostream>
#include <map>
#include <set>
#include <string>
#include <utility>
using namespace std;

int main() {
    int n;
    cin >> n;
    map<string, int> cnt;        // 이름 → 대기 수량
    set<pair<int, string>> waiting;  // (-개수, 이름): 맨 앞이 다음 차례

    for (int i = 0; i < n; i++) {
        string cmd, name;
        cin >> cmd;
        if (cmd == "serve") {
            if (waiting.empty()) {
                cout << "none\n";
                continue;
            }
            auto [neg, top] = *waiting.begin();
            cout << top << " " << -neg << "\n";
            waiting.erase(waiting.begin());
            cnt.erase(top);
            continue;
        }
        cin >> name;
        if (cnt.count(name)) waiting.erase({-cnt[name], name});  // 옛 기록 지우기
        if (cmd == "order") {
            int k;
            cin >> k;
            cnt[name] += k;
            waiting.insert({-cnt[name], name});
        } else {
            cnt.erase(name);
        }
    }
    for (const auto& [neg, name] : waiting) cout << name << " " << -neg << "\n";
    cout << waiting.size() << "\n";
    return 0;
}
