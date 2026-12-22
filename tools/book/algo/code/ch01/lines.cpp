#include <iostream>
using namespace std;

int main() {
    //[read
    int n, m, a[50][50];
    cin >> n >> m;
    for (int r = 0; r < n; r++)        // 위에서 아래로
        for (int c = 0; c < m; c++)    // 왼쪽에서 오른쪽으로
            cin >> a[r][c];
    //]
    //[row
    for (int r = 0; r < n; r++) {
        int top = a[r][0];             // 첫 값에서 시작
        for (int c = 1; c < m; c++)
            if (a[r][c] > top) top = a[r][c];
        cout << top << " ";
    }
    cout << "\n";
    //]
    //[col
    int bestCol = 0, bestSum = 0;
    for (int c = 0; c < m; c++) {      // 바깥이 열
        int sum = 0;                   // 열마다 0부터
        for (int r = 0; r < n; r++) sum += a[r][c];
        if (c == 0 || sum < bestSum) { // 더 작을 때만 바꿈
            bestSum = sum;
            bestCol = c;
        }
    }
    cout << bestCol + 1 << " " << bestSum << "\n";   // 1부터
    //]
}
