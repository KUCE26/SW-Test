#include <iostream>
using namespace std;

int n, k;
int w[25];
int answer = 0;

void solve(int idx, int sum) {
    if (idx == n) {
        if (sum == k) answer++;
        return;
    }
    solve(idx + 1, sum + w[idx]);
    solve(idx + 1, sum);  // 담지 않고 다음 과자로
}

int main() {
    cin >> n >> k;
    for (int i = 0; i < n; i++) cin >> w[i];
    solve(0, 0);
    cout << answer << "\n";
    return 0;
}
