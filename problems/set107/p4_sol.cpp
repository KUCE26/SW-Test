#include <algorithm>
#include <iostream>
using namespace std;

int n, k;
int num[20];
int pick[20];

void solve(int start, int cnt) {
    if (cnt == k) {
        for (int i = 0; i < k; i++) {
            if (i > 0) cout << " ";
            cout << pick[i];
        }
        cout << "\n";
        return;
    }
    for (int i = start; i < n; i++) {
        pick[cnt] = num[i];
        solve(i + 1, cnt + 1);  // 다음에는 i 뒤의 제품만 골라요
    }
}

int main() {
    cin >> n >> k;
    for (int i = 0; i < n; i++) cin >> num[i];
    sort(num, num + n);  // 정렬해 두면 출력 순서가 저절로 맞아요
    solve(0, 0);
    return 0;
}
