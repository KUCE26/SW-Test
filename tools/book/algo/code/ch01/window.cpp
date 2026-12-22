#include <iostream>
#include <string>
using namespace std;

int n, m, k;
string g[50];

//[clear
// (r, c)를 왼쪽 위로 하는 k×k 창에 벽이 없는가
bool clearAt(int r, int c) {
    for (int i = 0; i < k; i++)
        for (int j = 0; j < k; j++)
            if (g[r + i][c + j] == '#') return false;
    return true;
}
//]

int main() {
    cin >> n >> m >> k;
    for (int r = 0; r < n; r++) cin >> g[r];
    //[all
    int cnt = 0;
    for (int r = 0; r + k <= n; r++)      // 창이 판 안에 있는 동안
        for (int c = 0; c + k <= m; c++)
            if (clearAt(r, c)) cnt++;
    cout << cnt << "\n";
    //]
}
