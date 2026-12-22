#include <algorithm>
#include <iostream>
using namespace std;

int n, m, h[100][100];
int memo[100][100];            // 0 이면 아직 계산 전
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

//[dfs
int longest(int r, int c) {    // (r, c)에서 시작하는 내리막
    if (memo[r][c] != 0) return memo[r][c];   // 이미 안다
    int best = 1;              // 자기 칸만
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (h[nr][nc] >= h[r][c]) continue;   // 낮아질 때만
        best = max(best, 1 + longest(nr, nc));
    }
    return memo[r][c] = best;  // 적어 두고 돌려준다
}
//]

int main() {
    cin >> n >> m;
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++) cin >> h[r][c];
    //[main
    int answer = 0;
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++)
            answer = max(answer, longest(r, c));
    cout << answer << "\n";
    //]
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < m; c++) cout << memo[r][c] << " ";
        cout << "\n";
    }
}
