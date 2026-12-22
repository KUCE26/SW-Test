#include <iostream>
#include <set>
#include <string>
using namespace std;

int main() {
    int n;
    cin >> n;
    set<int> s;
    for (int i = 0; i < n; i++) {
        string cmd;
        cin >> cmd;
        if (cmd == "ends") {
            if (s.empty()) cout << "empty\n";
            else cout << *s.begin() << " " << *s.rbegin() << "\n";
            continue;
        }
        int x;
        cin >> x;
        if (cmd == "add") s.insert(x);
        else if (cmd == "del") s.erase(x);
        else cout << (s.count(x) ? "yes" : "no") << "\n";
    }
    cout << s.size() << "\n";
    return 0;
}
