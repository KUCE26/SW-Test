#include <functional>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    int n, k;
    cin >> n >> k;
    priority_queue<int, vector<int>, greater<int>> keep; // 가장 큰 K개만 보관
    for (int i = 0; i < n; i++) {
        int score;
        cin >> score;
        keep.push(score);
        if ((int)keep.size() > k) keep.pop(); // 가장 작은 것 탈락
        if (i > 0) cout << " ";
        if ((int)keep.size() < k) cout << -1;
        else cout << keep.top();
    }
    cout << "\n";
    return 0;
}
