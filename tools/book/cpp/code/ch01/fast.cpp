#include <iostream>
using namespace std;

//[main
int main() {
    ios::sync_with_stdio(false);  // C 입출력과 맞추기를 끈다
    cin.tie(nullptr);             // 읽기 전에 내보내기를 끈다

    int n;
    cin >> n;
    long long sum = 0;            // 큰 합 (2장)
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        sum += x;
    }
    cout << sum << "\n";          // endl 대신 "\n"
    return 0;
}
//]
