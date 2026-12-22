#include <iostream>
using namespace std;

int n, m, limit;
int h[50][50];
int len[50][50];  // 이 칸에서 시작하는 가장 긴 경로 (0이면 아직 모름)
int cnt[50][50];  // 그런 경로의 수
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

void dfs(int r, int c) {
    if (len[r][c] != 0) return;  // 이미 구한 칸
    len[r][c] = 1;
    cnt[r][c] = 1;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d];
        int nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        int up = h[nr][nc] - h[r][c];
        if (up <= 0 || up > limit) continue;
        dfs(nr, nc);
        if (len[nr][nc] + 1 > len[r][c]) {
            len[r][c] = len[nr][nc] + 1;
            cnt[r][c] = cnt[nr][nc];
        } else if (len[nr][nc] + 1 == len[r][c]) {
            cnt[r][c] = (cnt[r][c] + cnt[nr][nc]) % 10007;
        }
    }
}

int main() {
    cin >> n >> m >> limit;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            cin >> h[i][j];
    int best = 0, ways = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            dfs(i, j);
            if (len[i][j] > best) {
                best = len[i][j];
                ways = cnt[i][j];
            } else if (len[i][j] == best) {
                ways = (ways + cnt[i][j]) % 10007;
            }
        }
    }
    cout << best << " " << ways << "\n";
    return 0;
}
