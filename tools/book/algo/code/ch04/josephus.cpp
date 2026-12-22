#include <iostream>
#include <queue>
using namespace std;

int main() {
    int n, k;
    cin >> n >> k;
    //[loop
    queue<int> q;
    for (int i = 1; i <= n; i++) q.push(i);
    while (!q.empty()) {
        for (int t = 1; t < k; t++) {  // 앞의 k-1명은 뒤로
            q.push(q.front());
            q.pop();
        }
        cout << q.front() << " ";      // k번째 사람이 나간다
        q.pop();
    }
    cout << "\n";
    //]
}
