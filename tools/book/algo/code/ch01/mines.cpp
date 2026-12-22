#include <iostream>
#include <string>
using namespace std;

int n, m;
string board[50];

//[dir
// 위부터 시계 방향으로 여덟 곳
int dr[8] = {-1, -1, 0, 1, 1, 1, 0, -1};
int dc[8] = {0, 1, 1, 1, 0, -1, -1, -1};

bool inside(int r, int c) {
    return r >= 0 && r < n && c >= 0 && c < m;
}
//]

//[count
int around(int r, int c) {
    int cnt = 0;
    for (int d = 0; d < 8; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (!inside(nr, nc)) continue;       // 경계가 먼저
        if (board[nr][nc] == '*') cnt++;
    }
    return cnt;
}
//]

int main() {
    cin >> n >> m;
    for (int r = 0; r < n; r++) cin >> board[r];
    //[print
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < m; c++) {
            if (board[r][c] == '*') cout << '*';
            else cout << around(r, c);
        }
        cout << "\n";
    }
    //]
}
