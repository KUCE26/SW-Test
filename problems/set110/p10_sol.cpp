#include <algorithm>
#include <iostream>
using namespace std;

long long n, m, d;

// 남은 행에서 x 이하인 칸의 수
long long countUpTo(long long x) {
    long long total = 0;
    for (long long i = 1; i <= n; i++) {
        if (i % d == 0) continue; // 지워진 행
        total += min(m, x / i);
    }
    return total;
}

int main() {
    long long k;
    cin >> n >> m >> d >> k;
    long long low = 1, high = n * m, answer = n * m;
    while (low <= high) {
        long long mid = (low + high) / 2;
        if (countUpTo(mid) >= k) { // 더 작은 값도 되는지 보기
            answer = mid;
            high = mid - 1;
        } else {
            low = mid + 1;
        }
    }
    cout << answer << " " << countUpTo(answer - 1) << "\n";
    return 0;
}
