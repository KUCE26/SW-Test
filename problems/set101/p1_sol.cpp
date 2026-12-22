#include <iostream>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    for (int i = 0; i < n; i++) {
        int sum = 0;  // 줄마다 새로 0부터
        for (int j = 0; j < m; j++) {
            int x;
            cin >> x;
            sum += x;
        }
        cout << sum << "\n";  // 한 줄이 끝나면 출력
    }
    return 0;
}
