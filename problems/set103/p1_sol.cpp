#include <iostream>
#include <string>
using namespace std;

int dr[4] = {-1, 0, 1, 0};  // 위, 오른쪽, 아래, 왼쪽
int dc[4] = {0, 1, 0, -1};

int main() {
    string cmd;
    cin >> cmd;
    int r = 0, c = 0, d = 0;
    for (int i = 0; i < (int)cmd.size(); i++) {
        if (cmd[i] == 'R') {
            d = (d + 1) % 4;
        } else {
            r += dr[d];  // 보는 방향으로 한 칸
            c += dc[d];
        }
    }
    cout << r << " " << c << " " << d << "\n";
    return 0;
}
