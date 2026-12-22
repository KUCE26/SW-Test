#include <deque>
#include <iostream>
#include <string>
#include <utility>
using namespace std;

int dr[4] = {-1, 0, 1, 0};
int dc[4] = {0, 1, 0, -1};

int main() {
    int n, m, g;
    string cmd;
    cin >> n >> m >> g >> cmd;
    bool body[20][20] = {};  // 병정이 서 있는 칸
    deque<pair<int, int>> line;
    line.push_front({0, 0});
    body[0][0] = true;
    int d = 1;

    for (int t = 1; t <= (int)cmd.size(); t++) {
        if (cmd[t - 1] == 'L') d = (d + 3) % 4;
        if (cmd[t - 1] == 'R') d = (d + 1) % 4;
        int nr = line.front().first + dr[d];
        int nc = line.front().second + dc[d];
        int len = line.size();
        if (t % g != 0) {  // 자라지 않는 초: 꼬리를 먼저 비워요
            body[line.back().first][line.back().second] = false;
            line.pop_back();
        }
        if (nr < 0 || nr >= n || nc < 0 || nc >= m || body[nr][nc]) {
            cout << t << " " << len << "\n";
            return 0;
        }
        line.push_front({nr, nc});  // 새 머리
        body[nr][nc] = true;
    }
    cout << -1 << " " << line.size() << "\n";
    return 0;
}
