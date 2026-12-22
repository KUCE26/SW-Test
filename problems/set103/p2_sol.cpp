#include <iostream>
using namespace std;

int dr[4] = {-1, 0, 1, 0};
int dc[4] = {0, 1, 0, -1};

int main() {
    int n, m, r, c, d, k;
    cin >> n >> m >> r >> c >> d >> k;
    int step = 0;
    while (step < k) {
        int nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) break;
        r = nr;  // 안이면 실제로 이동
        c = nc;
        step++;
    }
    cout << r << " " << c << " " << step << "\n";
    return 0;
}
