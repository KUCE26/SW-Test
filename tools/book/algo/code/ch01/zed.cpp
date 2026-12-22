#include <iostream>
using namespace std;

int main() {
    int n, a[50][50];
    cin >> n;
    for (int r = 0; r < n; r++)
        for (int c = 0; c < n; c++) cin >> a[r][c];
    //[pick
    int sum = 0;
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < n; c++) {
            bool top = (r == 0);
            bool bottom = (r == n - 1);
            bool slash = (r + c == n - 1);     // 오른쪽 위 → 왼쪽 아래
            if (top || bottom || slash)        // 겹쳐도 한 번
                sum += a[r][c];
        }
    }
    cout << sum << "\n";
    //]
}
