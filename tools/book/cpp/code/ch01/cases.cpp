#include <iostream>
using namespace std;

int main() {
    //[loop
    int t;
    cin >> t;                         // 테스트 개수
    for (int tc = 1; tc <= t; tc++) {
        int n;
        cin >> n;                     // 이번 테스트의 수 개수
        int sum = 0;                  // 테스트마다 새로 0
        for (int i = 0; i < n; i++) {
            int x;
            cin >> x;
            sum += x;
        }
        cout << "#" << tc << " " << sum << "\n";
    }
    //]
    return 0;
}
