#include <iostream>
using namespace std;

int main() {
    int n;
    cin >> n;
    int mask = 0;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        mask |= 1 << x;  // 이미 켜져 있어도 그대로
    }
    int cnt = 0;
    for (int b = 0; b < 30; b++) {
        if (mask & (1 << b)) cnt++;
    }
    cout << mask << "\n" << cnt << "\n";
    return 0;
}
