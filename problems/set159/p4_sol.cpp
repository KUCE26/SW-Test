#include <deque>
#include <iostream>
#include <string>
using namespace std;

int main() {
    int n;
    cin >> n;
    deque<int> d;
    for (int i = 0; i < n; i++) {
        string cmd;
        cin >> cmd;
        if (cmd == "L" || cmd == "R") {
            int x;
            cin >> x;
            if (cmd == "L") d.push_front(x);
            else d.push_back(x);
        } else if (d.empty()) {
            cout << -1 << "\n";  // 비었으면 꺼낼 수 없어요
        } else if (cmd == "PL") {
            cout << d.front() << "\n";
            d.pop_front();
        } else {
            cout << d.back() << "\n";
            d.pop_back();
        }
    }
    if (d.empty()) cout << "empty";
    for (int x : d) cout << x << " ";
    cout << "\n";
    return 0;
}
