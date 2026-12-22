#include <iostream>
#include <stack>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> h(n), ans(n, -1);
    for (int i = 0; i < n; i++) cin >> h[i];
    stack<int> waiting;  // 아직 답이 없는 번호 (높이는 위로 갈수록 작거나 같아요)
    for (int i = 0; i < 2 * n; i++) {
        int cur = i % n;  // 두 바퀴 돌기
        while (!waiting.empty() && h[waiting.top()] < h[cur]) {
            ans[waiting.top()] = i - waiting.top();
            waiting.pop();
        }
        if (i < n) waiting.push(i);
    }
    for (int i = 0; i < n; i++) cout << ans[i] << " ";
    cout << "\n";
    return 0;
}
