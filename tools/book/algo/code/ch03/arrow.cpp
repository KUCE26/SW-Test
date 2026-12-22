#include <iostream>
#include <string>
using namespace std;

int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};

int main() {
    int n, turns, speed;
    cin >> n >> turns >> speed;
    string g[20];
    for (int i = 0; i < n; i++) cin >> g[i];
    int r = 0, c = 0, d = 1;                 // 오른쪽을 봄
    //[turns
    for (int t = 0; t < turns; t++) {        // 턴
        for (int s = 0; s < speed; s++) {    // 한 칸씩
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= n) {
                d = (d + 2) % 4;             // 뒤로 돌고
                break;                       // 이번 턴만 끝
            }
            r = nr, c = nc;
            size_t k = string("^>v<").find(g[r][c]);
            if (k != string::npos) d = k;    // 글자 번호가 곧 방향
        }
        cout << "(" << r << "," << c << ") ";
    }
    cout << "\n";
    //]
}
