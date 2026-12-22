#include <iostream>
#include <string>
using namespace std;

int main() {
    int n, m, r, c;
    string a[20], cmd;
    cin >> n >> m;
    for (int i = 0; i < n; i++) cin >> a[i];
    cin >> r >> c >> cmd;
    r--;  // 0부터 세기로 바꿈
    c--;

    int skip = 0;
    for (int i = 0; i < (int)cmd.size(); i++) {
        int nr = r, nc = c;
        if (cmd[i] == 'U') nr--;
        else if (cmd[i] == 'D') nr++;
        else if (cmd[i] == 'L') nc--;
        else nc++;
        // 밖인지 먼저 보고 그다음 바위인지 검사
        if (nr < 0 || nr >= n || nc < 0 || nc >= m || a[nr][nc] == '#') {
            skip++;
            continue;
        }
        r = nr;
        c = nc;
    }
    cout << r + 1 << " " << c + 1 << " " << skip << "\n";
    return 0;
}
