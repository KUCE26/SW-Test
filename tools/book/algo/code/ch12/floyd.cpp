#include <algorithm>
#include <iostream>
using namespace std;

const long long INF = 1000000000000000LL;   // 갈 수 없음
long long d[101][101];

int main() {
    int n, m;
    cin >> n >> m;
    //[init
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= n; j++) d[i][j] = (i == j) ? 0 : INF;
    while (m--) {
        int a, b, c;
        cin >> a >> b >> c;
        d[a][b] = min(d[a][b], (long long)c);  // 같은 길이 여럿
        d[b][a] = min(d[b][a], (long long)c);
    }
    //]
    //[floyd
    for (int k = 1; k <= n; k++)            // 거쳐 가는 곳이 바깥
        for (int i = 1; i <= n; i++)
            for (int j = 1; j <= n; j++)
                d[i][j] = min(d[i][j], d[i][k] + d[k][j]);
    //]
    int best = 0;
    long long bestSum = INF;
    for (int i = 1; i <= n; i++) {
        long long sum = 0;
        for (int j = 1; j <= n; j++) sum += d[i][j];
        if (sum < bestSum) { bestSum = sum; best = i; }
    }
    cout << best << " " << bestSum << "\n";
}
