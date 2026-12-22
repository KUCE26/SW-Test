#include <iostream>
using namespace std;

int n, need, len[10000];

//[ok
// 길이 x 로 자르면 need 개 이상 나오는가
bool ok(long long x) {
    long long count = 0;
    for (int i = 0; i < n; i++) count += len[i] / x;
    return count >= need;
}
//]

int main() {
    cin >> n >> need;
    for (int i = 0; i < n; i++) cin >> len[i];
    //[search
    long long low = 1, high = 1000000000, answer = 0;
    while (low <= high) {
        long long mid = (low + high) / 2;
        if (ok(mid)) {
            answer = mid;         // 일단 기억하고
            low = mid + 1;        // 더 긴 길이를 본다
        } else {
            high = mid - 1;       // 너무 길다
        }
    }
    //]
    cout << answer << "\n";
}
