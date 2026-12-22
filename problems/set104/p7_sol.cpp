#include <iostream>
#include <queue>
using namespace std;

int main() {
    int n;
    cin >> n;
    queue<int> q[6];  // 우선순위별 대기열
    bool done = false;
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
                done = true;
                break;  // 하나만 처리해요
            }
        }
    }
    if (!done) cout << -1;
    cout << "\n";
    return 0;
}
