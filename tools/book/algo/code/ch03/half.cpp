#include <iostream>
using namespace std;

int n, a[10][10];

//[turn
// 왼쪽 위 (r, c), 한 변 len 인 구역만 180도 돌린다
void turnHalf(int r, int c, int len) {
    int old[10][10];
    for (int i = 0; i < len; i++)            // ① 구역 복사
        for (int j = 0; j < len; j++) old[i][j] = a[r + i][c + j];
    for (int i = 0; i < len; i++)            // ② 새 자리에 쓰기
        for (int j = 0; j < len; j++)
            a[r + i][c + j] = old[len - 1 - i][len - 1 - j];
}
//]

int main() {
    cin >> n;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) cin >> a[i][j];
    turnHalf(1, 1, 3);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) cout << a[i][j] << " ";
        cout << "\n";
    }
}
