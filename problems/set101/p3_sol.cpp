#include <iostream>
using namespace std;

int main() {
    int n, m;
    int a[50][50];
    cin >> n >> m;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            cin >> a[i][j];

    int best = -1000000, num = 0;  // 음수 합도 있으므로 아주 작게 시작
    char kind = 'R';
    for (int i = 0; i < n; i++) {
        int sum = 0;
        for (int j = 0; j < m; j++) sum += a[i][j];
        if (sum > best) {
            best = sum;
            kind = 'R';
            num = i + 1;
        }
    }
    for (int j = 0; j < m; j++) {
        int sum = 0;
        for (int i = 0; i < n; i++) sum += a[i][j];
        if (sum > best) {  // 클 때만 바꿔서 동점이면 먼저 본 줄이 남아요
            best = sum;
            kind = 'C';
            num = j + 1;
        }
    }
    cout << kind << " " << num << " " << best << "\n";
    return 0;
}
