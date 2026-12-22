#include <iostream>
using namespace std;

int main() {
    int t;
    cin >> t;
    for (int tc = 1; tc <= t; tc++) {
        int a, b;
        cin >> a >> b;
        // 번호, 합, 차 순서
        cout << "#" << tc << " " << a + b << " " << a - b << "\n";
    }
    return 0;
}
