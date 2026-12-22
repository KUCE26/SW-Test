#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> after[1001];
    int indegree[1001] = {0}; // 아직 빌드하지 않은 선행 모듈의 수
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        after[a].push_back(b);
        indegree[b]++;
    }
    queue<int> ready;
    for (int i = 1; i <= n; i++) {
        if (indegree[i] == 0) ready.push(i);
    }
    vector<int> order;
    while (!ready.empty()) {
        int now = ready.front();
        ready.pop();
        order.push_back(now);
        for (int i = 0; i < (int)after[now].size(); i++) {
            int next = after[now][i];
            indegree[next]--;
            if (indegree[next] == 0) ready.push(next);
        }
    }
    if ((int)order.size() < n) {
        cout << -1 << "\n";
    } else {
        for (int i = 0; i < n; i++) cout << order[i] << " ";
        cout << "\n";
    }
    return 0;
}
