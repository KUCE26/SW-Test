#include <iostream>
#include <string>
using namespace std;

int main() {
    int n, q;
    cin >> n >> q;
    int mask = 0;
    for (int i = 0; i < q; i++) {
        string cmd;
        cin >> cmd;
        if (cmd == "count") {
            int cnt = 0;
            for (int b = 0; b < n; b++)
                if (mask & (1 << b)) cnt++;
            cout << cnt << "\n";
            continue;
        }
        int x;
        cin >> x;
        if (cmd == "on") mask |= 1 << x;
        else if (cmd == "off") mask &= ~(1 << x);
        else if (cmd == "flip") mask ^= 1 << x;
        else cout << ((mask & (1 << x)) ? 1 : 0) << "\n";
    }
    // 끝 상태를 0번부터 출력해요
    for (int b = 0; b < n; b++) cout << ((mask >> b) & 1);
    cout << "\n";
    return 0;
}
