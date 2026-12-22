#include <functional>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>
using namespace std;

int main() {
    int n, m, k;
    cin >> n >> m >> k;
    vector<bool> isOffice(n + 1, false);
    for (int i = 0; i < k; i++) {
        int office;
        cin >> office;
        isOffice[office] = true;
    }
    vector<vector<pair<int, long long>>> edge(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        long long c;
        cin >> a >> b >> c;
        edge[a].push_back({b, c});
        edge[b].push_back({a, c});
    }
    // 상태 번호 = 도시 * 3 + 할인권 (0: 없음, 1: 가짐, 2: 씀)
    vector<long long> dist((n + 1) * 3, -1);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    int start = 1 * 3 + (isOffice[1] ? 1 : 0);
    dist[start] = 0;
    pq.push({0, start});
    while (!pq.empty()) {
        long long d = pq.top().first;
        int node = pq.top().second / 3;
        int coupon = pq.top().second % 3;
        pq.pop();
        if (d > dist[node * 3 + coupon]) continue;
        for (int i = 0; i < (int)edge[node].size(); i++) {
            int next = edge[node][i].first;
            long long price = edge[node][i].second;
            for (int use = 0; use <= 1; use++) {
                if (use == 1 && coupon != 1) continue; // 가지고 있어야 사용
                long long nd = d + (use == 1 ? price / 2 : price);
                int after = (use == 1) ? 2 : coupon;
                if (after == 0 && isOffice[next]) after = 1; // 발급소에서 받기
                int state = next * 3 + after;
                if (dist[state] == -1 || nd < dist[state]) {
                    dist[state] = nd;
                    pq.push({nd, state});
                }
            }
        }
    }
    long long answer = -1;
    for (int c = 0; c < 3; c++) {
        long long d = dist[n * 3 + c];
        if (d != -1 && (answer == -1 || d < answer)) answer = d;
    }
    cout << answer << "\n";
    return 0;
}
