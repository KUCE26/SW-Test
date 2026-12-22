#include <iostream>
using namespace std;

int main() {
    int n, c, k, t;
    int count[20] = {};
    cin >> n >> c >> k >> t;
    int pos = 0, dir = 1, last = 0;
    int jump = k % n;  // 한 바퀴 넘는 만큼은 버림
    for (int i = 1; i <= c; i++) {
        count[pos]++;
        last = pos + 1;
        if (i % t == 0) dir = -dir;  // 작업을 배정한 뒤 방향 바꿈
        pos = (pos + dir * jump + n) % n;  // 음수가 되지 않게 n 더하기
    }
    for (int i = 0; i < n; i++) {
        if (i > 0) cout << " ";
        cout << count[i];
    }
    cout << "\n" << last << "\n";
    return 0;
}
