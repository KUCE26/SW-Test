#include <iostream>
#include <queue>
using namespace std;

int main() {
    int n;
    cin >> n;
    queue<int> q[6];  // 신분별 줄
    bool met = false;
    for (int i = 0; i < n; i++) {
        char cmd;
        cin >> cmd;
        if (cmd == 'C') {
            int x, p;
            cin >> x >> p;
            q[p].push(x);
        } else if (cmd == 'G') {
            int p;
            cin >> p;
            if (p == 5) continue;
            while (!q[p].empty()) {  // 앞에서부터 옮겨야 순서가 유지돼요
                q[p + 1].push(q[p].front());
                q[p].pop();
            }
        } else {
            for (int p = 5; p >= 1; p--) {
                if (q[p].empty()) continue;
                cout << q[p].front() << " ";
                q[p].pop();
                met = true;
                break;  // 한 명만 만나요
            }
        }
    }
    if (!met) cout << -1;
    cout << "\n";
    return 0;
}
