#include <functional>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<int>> after(n + 1);
    vector<int> indegree(n + 1, 0);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        after[a].push_back(b);
        indegree[b]++;
    }
    priority_queue<int, vector<int>, greater<int>> ready; // 번호 작은 것 먼저
    for (int i = 1; i <= n; i++) {
        if (indegree[i] == 0) ready.push(i);
    }
    vector<int> order;
    while (!ready.empty()) {
        int now = ready.top();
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
        return 0;
    }
    for (int i = 0; i < n; i++) {
        if (i > 0) cout << " ";
        cout << order[i];
    }
    cout << "\n";
    return 0;
}
