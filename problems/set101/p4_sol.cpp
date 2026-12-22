#include <iostream>
using namespace std;

int main() {
    int n, sum = 0;
    cin >> n;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            int x;
            cin >> x;
            bool edge = (i == 0 || i == n - 1 || j == 0 || j == n - 1);  // 테두리
            bool diag = (i == j || i + j == n - 1);  // 두 대각선
            if (edge || diag) sum += x;  // 겹쳐도 한 번만
        }
    }
    cout << sum << "\n";
    return 0;
}
