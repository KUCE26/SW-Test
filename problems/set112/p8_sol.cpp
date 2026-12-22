#include <algorithm>
#include <iostream>
using namespace std;

long long dist[101][101];

int main() {
    int n, m, f;
    cin >> n >> m >> f;
    const long long FAR = 1000000000000LL;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            dist[i][j] = (i == j) ? 0 : FAR;
        }
    }
    for (int i = 0; i < m; i++) {
        int a, b;
        long long c;
        cin >> a >> b >> c;
        dist[a][b] = min(dist[a][b], c); // 한 방향, 가장 짧은 것
    }
    int place[101];
    for (int i = 0; i < f; i++) cin >> place[i];
    for (int k = 1; k <= n; k++) { // 거쳐 가는 곳이 바깥
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++) {
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);
            }
        }
    }
    int best = -1;
    long long bestTime = FAR;
    for (int v = 1; v <= n; v++) {
        long long latest = 0;
        for (int i = 0; i < f; i++) latest = max(latest, dist[place[i]][v]);
        if (latest < bestTime) { // 같으면 작은 번호 유지
            bestTime = latest;
            best = v;
        }
    }
    if (best == -1) cout << -1 << "\n";
    else cout << best << " " << bestTime << "\n";
    return 0;
}
