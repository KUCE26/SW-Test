#include <algorithm>
#include <iostream>
using namespace std;

int t[10005];

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> t[i];
    sort(t, t + n);  // 처리 시간이 짧은 작업부터
    long long now = 0;
    long long total = 0;
    for (int i = 0; i < n; i++) {
        total += now;  // 지금까지 흐른 시간만큼 기다림
        now += t[i];
    }
    cout << total << "\n";
    return 0;
}
