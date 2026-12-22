#include <iostream>
#include <string>
using namespace std;

int main() {
    int n, m, k;
    string a[15];
    cin >> n >> m >> k;
    for (int i = 0; i < n; i++) cin >> a[i];

    int best = 0, count = 0;
    // 왼쪽 위 (r1, c1)와 오른쪽 아래 (r2, c2)를 모두 골라요
    for (int r1 = 0; r1 < n; r1++) {
        for (int c1 = 0; c1 < m; c1++) {
            for (int r2 = r1; r2 < n; r2++) {
                for (int c2 = c1; c2 < m; c2++) {
                    int blocked = 0;
                    for (int i = r1; i <= r2; i++)
                        for (int j = c1; j <= c2; j++)
                            if (a[i][j] == '#') blocked++;
                    if (blocked > k) continue;
                    int area = (r2 - r1 + 1) * (c2 - c1 + 1);
                    if (area > best) {
                        best = area;
                        count = 1;  // 더 넓은 것이 나오면 다시 세기
                    } else if (area == best) {
                        count++;
                    }
                }
            }
        }
    }
    cout << best << " " << count << "\n";
    return 0;
}
