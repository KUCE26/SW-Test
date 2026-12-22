#include <algorithm>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int n, m;
int board[100][100];
int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};

bool inside(int r, int c) {
    return 0 <= r && r < n && 0 <= c && c < m;
}

int solve() {
    int best = -1;           // 답이 없을 때의 값부터 정한다
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++) {
            int sum = board[r][c];
            for (int d = 0; d < 4; d++)
                if (inside(r + dr[d], c + dc[d]))
                    sum += board[r + dr[d]][c + dc[d]];
            best = max(best, sum);
        }
    return best;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    for (int tc = 1; tc <= t; tc++) {
        cin >> n >> m;       // 테스트마다 모두 새로 읽는다
        for (int r = 0; r < n; r++)
            for (int c = 0; c < m; c++) cin >> board[r][c];
        cout << "#" << tc << " " << solve() << "\n";
    }
}
