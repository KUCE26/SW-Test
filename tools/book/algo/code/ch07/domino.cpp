#include <iostream>
using namespace std;

int h, w;
bool filled[8][8];

//[solve
int solve(int pos) {           // pos = 행 * w + 열
    while (pos < h * w && filled[pos / w][pos % w]) pos++;
    if (pos == h * w) return 1;            // 빈칸 없음: 한 가지
    int r = pos / w, c = pos % w, ways = 0;
    if (c + 1 < w && !filled[r][c + 1]) {  // 가로로 놓기
        filled[r][c] = filled[r][c + 1] = true;
        ways += solve(pos + 1);
        filled[r][c] = filled[r][c + 1] = false;
    }
    if (r + 1 < h) {                       // 세로로 놓기
        filled[r][c] = filled[r + 1][c] = true;
        ways += solve(pos + 1);
        filled[r][c] = filled[r + 1][c] = false;
    }
    return ways;
}
//]

int main() {
    cin >> h >> w;
    cout << solve(0) << "\n";
}
