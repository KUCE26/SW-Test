#include <algorithm>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<long long> ready(n + 1), length(n + 1); // ready: 가장 이른 시작 시각
    for (int i = 1; i <= n; i++) cin >> ready[i] >> length[i];
    vector<vector<pair<int, long long>>> after(n + 1);
    vector<int> indegree(n + 1, 0);
    for (int i = 0; i < m; i++) {
        int a, b;
        long long delay;
        cin >> a >> b >> delay;
        after[a].push_back({b, delay});
        indegree[b]++;
    }
    queue<int> q;
    for (int i = 1; i <= n; i++) {
        if (indegree[i] == 0) q.push(i);
    }
    int done = 0, last = 0;
    long long latest = 0;
    while (!q.empty()) {
        int now = q.front();
        q.pop();
        done++;
        long long finish = ready[now] + length[now];
        if (finish > latest || (finish == latest && now < last)) {
            latest = finish;
            last = now;
        }
        for (int i = 0; i < (int)after[now].size(); i++) {
            int next = after[now][i].first;
            ready[next] = max(ready[next], finish + after[now][i].second); // 가장 늦는 조건
            indegree[next]--;
            if (indegree[next] == 0) q.push(next);
        }
    }
    if (done < n) cout << -1 << "\n";
    else cout << latest << " " << last << "\n";
    return 0;
}
