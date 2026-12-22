#include <iostream>
using namespace std;

int main() {
    int h, w, n;
    cin >> h >> w >> n;

    bool visited[50][50] = {};
    int r = 0, c = 0, ignored = 0, cells = 1;
    visited[0][0] = true;

    for (int i = 0; i < n; i++) {
        char cmd;
        cin >> cmd;
        if (cmd == 'X') break;          // 전원 끄기

        int nr = r, nc = c;
        switch (cmd) {
            case 'U': nr--; break;
            case 'D': nr++; break;
            case 'L': nc--; break;
            case 'R': nc++; break;
        }
        if (nr < 0 || nr >= h || nc < 0 || nc >= w) {
            ignored++;
            continue;                   // 제자리
        }
        r = nr;
        c = nc;
        if (!visited[r][c]) {           // 처음 밟는 칸
            visited[r][c] = true;
            cells++;
        }
    }

    cout << r << " " << c << "\n" << ignored << "\n" << cells << "\n";
    return 0;
}
