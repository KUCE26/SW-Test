#include <algorithm>
#include <iostream>
using namespace std;

int n, k, pos[100000];

//[ok
// 이웃한 가로등 사이를 d 이상으로 k개 세울 수 있는가
bool ok(int d) {
    int count = 1, last = pos[0];     // 맨 왼쪽에 하나
    for (int i = 1; i < n; i++) {
        if (pos[i] - last < d) continue;
        count++;                      // 되는 첫 자리에 바로 세움
        last = pos[i];
    }
    return count >= k;
}
//]

int main() {
    cin >> n >> k;
    for (int i = 0; i < n; i++) cin >> pos[i];
    sort(pos, pos + n);
    int low = 1, high = 1000000000, answer = 0;
    while (low <= high) {
        int mid = (low + high) / 2;
        if (ok(mid)) { answer = mid; low = mid + 1; }
        else high = mid - 1;
    }
    cout << answer << "\n";
}
