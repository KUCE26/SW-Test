#include <iostream>
#include <string>
using namespace std;

//[dir
// 0 위, 1 오른쪽, 2 아래, 3 왼쪽
int dr[4] = {-1, 0, 1, 0};
int dc[4] = {0, 1, 0, -1};
int turnRight(int d) { return (d + 1) % 4; }
int turnLeft(int d)  { return (d + 3) % 4; }   // -1 과 같음
int turnBack(int d)  { return (d + 2) % 4; }
//]

int main() {
    int n, m;
    string cmd;
    cin >> n >> m >> cmd;
    int r = n - 1, c = 0, d = 0, hit = 0;    // 왼쪽 아래, 위를 봄
    //[step
    for (char ch : cmd) {
        if (ch == 'L') d = turnLeft(d);
        else if (ch == 'B') d = turnBack(d);
        else {                               // 'F' 한 칸 앞으로
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) {
                hit++;                       // 벽: 제자리
                continue;
            }
            r = nr, c = nc;                  // 갈 수 있을 때만 이동
        }
    }
    cout << r << " " << c << " " << d << " " << hit << "\n";
    //]
}
