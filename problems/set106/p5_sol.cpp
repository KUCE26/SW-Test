#include <iostream>
#include <queue>
using namespace std;

int dist[100001];

int main() {
    int s, t, limit;
    cin >> s >> t >> limit;
    for (int i = 0; i <= limit; i++) dist[i] = -1;
    queue<int> q;
    dist[s] = 0;
    q.push(s);
    while (!q.empty()) {
        int x = q.front();
        q.pop();
        int next[3] = {x + 3, x - 2, x * 2};
        for (int i = 0; i < 3; i++) {
            int y = next[i];
            if (y < 0 || y > limit || dist[y] != -1) continue;  // 범위 먼저
            dist[y] = dist[x] + 1;
            q.push(y);
        }
    }
    cout << dist[t] << "\n";
    return 0;
}
